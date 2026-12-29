# PUSH — a full-credit dual prefix for a strict chain

## §0

Result: At a sufficiently large hard prime with a divisor `m≡11 (20)` of `5p+1` in `[1024 p^.1,p^.124]`, one can prepend a power-sized strict decrease to [THREE](../z131/THREE.md), giving four strict whole-debt decreases (§§2–3). This branch occurs on a positive relative proportion in each hard class (§4), not necessarily on a positive proportion without the easier exits there.

Label: §1 PROVED, elementary. §§2–3 CONDITIONAL on exactly the input stack of [THREE](../z131/THREE.md) §§0–2 (including INTERSECT (1),(9), SIDESTEP (4), the adaptations of Hughes arXiv:2612.15815v1 proof internals and Dirichlet GRH, external Lean check of the latter reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed), plus classical GRH prime-character bounds, Mertens, CRT and Bonferroni. Only §2's modified MESH supply and the new prefix are needed for two strict decreases here (PROVED relative to MESH's §0 inputs, reciprocity and Bonferroni; no Hughes). §4 density PROVED relative to Bombieri–Vinogradov, fixed-AP PNT and partial summation.

Scope: At each selected level the displayed lift attains the unrestricted minimum over both types; its credit pays the preceding debt. Not a minimum over levels, not inherited credit at every step. No claim for primes lacking the indicated divisor, no payment of the terminal debt or proof of ES. Ineffective, numerically vacuous as in THREE.

Review: none.

Triage: NULL (partial descent on a branch).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No split auxiliary t of class 3 mod 4 at an odd unit square. The terminal prime twist also uses p.|
|F2 numerator eight|The coefficient 4 is square; the displayed labels and parities are for 4 only. No prediction at 131,241.|
|F3 composites|Prime p in the twists and coprimalities. No prediction at 4545.|
|F4 restricted|Not even a triple from the chain, no restricted prediction at 409,2521,3361.|

All sampling for the chain, including near squares, fixes p. Its large counts are of unpaid minima. Averaging p in §4 is only to locate the branch. A final divisor at a tied modulus is not inferred.

## 1. A dual Type II lock

Fix a prime `p≡1 (8)`. At a direct level `k≡3 (4)`, `0<k<p`, put `x=(p+k)/4`. In positive integers take

    T=1 (I) or p (II),     F|x,     k|T+4Fu²,     a=(u,x/F),
    z=u/a (debt),      Fa (credit),     v=x/(Fa).

Write `S(n)` for the largest s with `s²|n`. The complement calculation is that of [CHARGE](../z129/CHARGE.md) §3 and [FREE](../z131/FREE.md) §2; compare also the Type I lock of [ONE](../z131/ONE.md) §1.

Suppose

    x=Gd,      k | 1+d y²,      y odd.                                 (1)

Thus the lift `F=G,u=d y` is II with credit **x**, debt y: multiply `1+d y²` by p and use `4x≡p (k)`. Put

    W₂=y/(y,S(G)),       W₁=y/(y,G S(d/4)) if 4|d,  +∞ otherwise,
    W=min(W₁,W₂),        C=x/k.

**Lemma.** The unrestricted minimum is W if

    16 C² G² W⁴ y⁴ + 4G² W² < k.                                      (2)

When `W=W₂` it is attained at full credit. In particular for `4∤d`, `(G,y)=1`, the exhibited lift minimizes. An even y in (1) would never minimize: `F=d,u=y/2` gives I of debt ≤`y/2`.

**Proof.** Write `s=(y,S(G))`. The full-credit II lift with coefficient `G/s²`, gcd `d s²` and debt `y/s` works by the same (1). When `4|d`, write `d/4=g t²` with g squarefree. The I lift `F=g,u=t y` has debt `y/(y,4Gt)=W₁`, since `x/g=4Gt²`.

For any competitor at `z≤W` we have `p y²≡−4G (k)` by (1). Multiplying by v gives

    I: k | y² v − 4G a z²,          II: k | v+a z².

In I equality gives `d y²=4F a² z²`, so `4|d`. In the preceding notation necessarily `F=g e²`, `e a z=t y` and `e a |x/g` since `Fa|x`. Thus `e a | (t y,4Gt²)` and `z≥W₁`. Otherwise in I, and always in II, either `v≥k/(2y²)` or `a≥k/(4G W²)` (in I a nonzero difference has magnitude ≥k).

For large v, `Fa²≤4 C² y⁴`. I is excluded by (2) since `1+4Fa² z²<k`. In II, `k|Fa² z² y²−G` forces equality by (2), hence `y²|G` and `W₂=1`. For large a, `Fv²≤16 C² G² W⁴`. Multiplying the congruences by `Fv` and using `x y²≡−G (k)` gives

    I: k | Fv² y⁴ + 4G² z²,          II: k | Fv² y² − G z².

Thus (2) excludes I and implies equality in II. Then `(y/(y,z))²|G`, so `z≥W₂`. This proves the lemma. ∎

A parametrization uses `m|p h+1` and `4hG=m+y²`, all positive integers. Then

    d=(ph+1)/m,       k=4Gd−p=(p y²+4G)/m,       k h=1+d y².         (3)

Require `k<p`; it is sufficient that `m>y²` and `4G<p`. If `m=p^{α+o(1)}, y=p^{β+o(1)}, h=p^{γ+o(1)}`, then `G≍m/h`, `k≥p y²/m`, `C≤m/(2y²)` since `k<p`. Hence `5α−2γ+2β<1` suffices for (2) with `W≤y`.

## 2. A prefix at a divisor of the inverse shift

Use `p` prime in `{1,121,169,289,361,529} mod 840`, `L=log p, w=log L, X=p^.05`. Assume

    m | 5p+1,          m≡11 mod 20,          1024 X² ≤ m ≤ p^.124.    (4)

No primality of m. We use `h=5` in (3). We will select the **same H** as in [MESH](../z131/MESH.md) §2, now required to satisfy

    32X<Pq=4H−1≤64X,     H≡3 mod 10,     (H,m)=1,
    G=(m+H²)/20,         t | p+4G²,       (G,(t+1)/4)=1,           (5)

with t prime in `(L⁸,L¹⁶]`, `t≡3 mod 8`. These replace MESH's old t tests at H, which we do **not** impose. Here P is the profiled squarefree product split for `−p` in MESH with the precise growing partition and deletions of THREE §1; q is a split prime in `(Q,2Q]`, `Q=32X/P`.

**Locks.** At `k₀=(p+4G²)/t` the lift `F=1,u=G` has credit 1 since `t x₀=p(t+1)/4+G²`. This is a direct level and [CHARGE](../z129/CHARGE.md) §3 (2) applies with `R=G²` and debt G: the larger bound costs at most `p^{8·.124+o(1)}` against `k₀≥p^{1−o(1)}`. At `k₁=(p H²+4G)/m` take (3) with `y=H`. Indeed `H<17X`, so `m>H²`, and `4G<p`. Here `d=(5p+1)/m≡2 (4)` and `(H,G)=1` by (5); (2) follows from `5·.124+2·.05<1`. Thus `(1,G) → (Gd,H)` are unrestricted minima, `G/H≫X`. There is no need for H to be coprime to d.

**Supply for each P.** We show the proportion of split q satisfying (5) is `≫w^{-O(1)}`. First choose t additionally satisfying

    t≡1 mod 15,     (−p/t)=1,     ((m²+100p)/t)=−1,     t∤m.

Symbols with prime denominator in this display are Legendre symbols. These t have reciprocal sum bounded above and below by positive constants. Indeed `m²+100p≡5 mod 8`, is odd, prime to `5p` and its squarefree part cannot be 1 or 3. Thus its quadratic character has a ramified prime outside `2,3,5,p`; the first twist remains ramified at p. Apply the GRH log-weighted prime estimate `O(√Y log²(DY))` for conductor `D≤p^{O(1)}` to the two projections and their product in the fixed AP, and partial summation from `L⁸`; the `O(L)` prime factors of m cost `o(1)` reciprocal mass. For `z²≡−p mod t`, the two factors `−m±10z` have nonsquare product. Choose the square one and one of its two nonzero square roots as H mod t with `4H−1` a unit. Then `20G≡±10z mod t`, as required.

Condition q on `Pq≡11 mod 40`, equivalent to the class of H. This is a reduced class, costing a constant factor. The resulting split q are relatively uniform on units at any additional coprime modulus of size `p^{o(1)}` prime to p, with relative errors `p^{−.025+o(1)}` by MESH §2's GRH argument. For fixed t the chosen H class costs `1/(t−1)` in this model since `P` has no factors below `L^{10⁹}`. For the coprimality with `(t+1)/4` exclude `m+H²≡0 mod r` at each prime divisor r, all ≥7 by the t classes. Also exclude `H≡0` for every prime `r|m`, `r≤L²`; here 2,5 never occur. These primes are disjoint from t, from 40 and from P. When both exclusions occur at one r the latter already excludes the former. Hence for `r≥7` at most two of the `r−1` unit classes of q are excluded, and at 3 at most one of two. By Mertens through `L¹⁶` the survival product is `≫w^{−2}`.

For precision, use lower Bonferroni through an odd order just above `100w` in this union of forbidden events. The independent-model first omitted sum is at most `(O(log w))^j/j!` at that order j, negligible relative to the product. The common t choice multiplies these costs. There are `exp(O(w²))` terms, moduli and class counts at most `exp(O(w²))` since there are `O(L)` primes and each is `≤L¹⁶`. Thus the GRH errors remain negligible. For distinct t's discard the exclusions and bound the simultaneous orientation probability by `O(1/(t t′))`. By the second moment a proportion `≫w^{-4}` of the conditioned q works. To remove `r|m, r>L²` with `r|H`, a divisor of P cannot occur; otherwise q lies in one residue, costing `O(Q/r+1)` integers. To avoid a log loss here one can use the same GRH bound for `L²<r≤L⁴` (cost `O(1/r)` in proportion), then the trivial count for `r>L⁴`. The total proportion lost is `O(L^{-1})` by `O(L)` primes and the split-prime count `≫Q/L`. This proves (5)'s supply.

## 3. Four strict decreases

**Conclusion.** Subject to §0, at each sufficiently large p satisfying (4) the following Type II lifts attain unrestricted minima at the five selected direct levels, written as (credit, debt):

    (1,G) → (Gd,H) → (H,b) → (bs,c) → (cj,z),
    G/H≫X,    H>4b,       X<b<2X,       X/4<c<X/2,
    X L^−.005<z<2X L^−.005.                                          (6)

One gets at least `X L^−.391` distinct b and `X L^−1.80` distinct c, not a product count.

**Proof.** Keep exactly [THREE](../z131/THREE.md) §§1–2's parameters, in particular `B=D, D|b`, and MESH `g₀=1`. At each profiled P of §2 here the qualifying q have the same polynomial-in-w lower fraction as needed in MESH §2. Use its discrepancy bound on **all** the split q with `Pq≡−1 mod4` before imposing (5): losing `o(w^{-4})` of them is harmless, and it gives `≫2^J/B` roots b of `b²≡−4p mod Pq` in the required class and interval for each retained q, J the MESH quota total. This uses no conditional equidistribution of roots after the extra t tests. The level `(p+4H² b²)/(Pq)` is unchanged and the same CHARGE lock gives credit H and minimum b. For repeated b, q divides `b²+4p`, so only `O(1)` q and at most the MESH maximum-dyad weight many P per q; keep one t per q,P. Thus MESH (5), (1) and the deletion interface (4) hold for this new population (a fixed polynomial in w is harmless in the log errors). All the upper bounds there are unchanged since they are on the ambient progression. In particular we need not prove a joint determinant estimate involving m or t.

Now apply the assembly in THREE §2 from the incoming weight onward: MANY deletes by the same profiles on this progression, REACH's reverse bound discards bad c after passing to distinct b, and SIDESTEP supplies the terminal label. The existence of the old t at H is not used in any of these estimates; (5) here furnishes the two earlier levels instead. This proves (6). Stopping at b uses just MESH's supply and unweighted conversion (no deletion needed), hence also gives `≥X L^−.391` values there independently of the newer sign estimates. ∎

## 4. Branch size and limitations

At each fixed hard residue a modulo 840 and large Y, take all primes `Y^.11<m≤Y^.12`, `m≡11 (20)`. For `Y<p≤2Y`, (4)'s size bounds hold eventually. The number of incidences at `p≡a (840)` is asymptotic to

    (Li(2Y)−Li(Y)) / φ(840) · log(.12/.11) / φ(20).

Indeed use the one reduced class modulo `840m` prescribed by `m|5p+1` and the class a. Bombieri–Vinogradov through `840 Y^.12` gives summably small errors, and fixed-AP PNT with partial summation gives the reciprocal sum. A p has boundedly many such prime divisors by size. This proves the positive lower relative density, not that any given p is in the family.

**Earlier exits.** [z127 WILD](../z127/WILD.md) §2 applies: a prime factor `11 (20)` of `5p+1` gives a negative label since `χ_p(m)=(−5/m)=−1`, and the Jacobi calculation works for any m in (4). In fact `3∤m` is not required for this calculation. When `p≡4 (5)` there is an immediate Type I payment there. When `p≡1 (5)` the elementary tests there already pay unless all prime factors of `(5p+1)/6` are 1 mod 5. We claim no density in this residual case, no exclusion of any other payment, and no implication from a long chain to a payment.

**Open.** For varying h in (3), a root to `H²≡−m mod 4h` must still land at the desired H. Taking h comparable to m gains the length for a divisor search but leaves a square-root-sized target interval (since `H²<m`). Taking h well below H loses that length; for (4) we assume the divisor and use variation of H only after it has been selected. This bypasses rather than solves the transport of MESH's incoming weight through the c-selection. The loss `L^{−(2 log 2−1)−o(1)}` on passing to distinct b is still present.
