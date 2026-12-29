# PUSH — a full-credit dual prefix for a strict chain

## §0

Result: At a sufficiently large hard prime with a divisor `m≡11 (20)` of `5p+1` in `[1024 p^.1,p^.124]`, one can prepend a power-sized strict decrease to [THREE](../z131/THREE.md), giving four strict whole-debt decreases on five Type II levels (§§2–3). This starts **higher**, at `G≍m`; THREE's terminal debt `z≍p^.05 (log p)^−.005` and counts are unchanged. The branch has positive lower relative density in each hard class (§4), but [z127 WILD](../z127/WILD.md) §§2–2.1 already pays all of it at `p≡4 (5)` and all but at most a relative-density-zero residual at `p≡1 (5)`.

Result (§§5–6): At almost all hard primes a common gcd supplies `(log p)^{log 2−o(1)}` distinct locked full-credit debts above `exp(log p/(log log p)⁵)` and a strict decrease to three. On a positive lower proportion in each hard class one can have this many debts at power scale and any fixed number of power-factor decreases, followed by either three or the §3 tail. **Every input constructed in §§5.2–3 is already ES-paid**: the residue-2 primes used there suffice with m (§5.2), before §6's separate classical `5p+1` divisor payment. Neither construction of long lists applies on the WILD residual. There the full-credit quotient-five floor is three when that shift is active (§6); §5.1 gives a sufficient condition for attainment at an unrestricted level minimum.

Label: §§1,5.1 (before the alternative tail) and §6's identities, residual floor and quotient-two test PROVED, elementary, using §1's lock for the unrestricted attainment at large p and [CHARGE](../z129/CHARGE.md) §3 for sterility. §§2–3 CONDITIONAL on the input stack of [THREE](../z131/THREE.md) §§0–2 (including INTERSECT (1),(9), SIDESTEP (4), the adaptations of Hughes arXiv:2612.15815v1 proof internals and Dirichlet GRH, external Lean check of the latter reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed), plus classical GRH prime-character bounds, Mertens, CRT and Bonferroni. The prefix through b alone is PROVED relative to Dirichlet GRH, [MESH](../z131/MESH.md) §0's inputs, reciprocity and Bonferroni; no Hughes. §5's alternative tail uses §§2–3 with their labels. The distribution results in §§4–6 (including the reserved exit's frequency) are PROVED unconditionally, relative to §1, Bombieri–Vinogradov (BV, moduli through `840Y^.176` suffice), fixed-AP PNT and Mertens, partial summation, Chebyshev and Markov. The earlier exits in §4 use WILD §§2–2.1.

Scope: In the chains the displayed lift attains the unrestricted minimum over both types at each selected level; its credit pays the preceding debt. Not a minimum over levels, not cumulative credit. [TWO](../z131/TWO.md) already gives two decreases at every sufficiently large hard prime relative to its GRH/Hughes inputs; see §5 for RANK and RELAY. Chain length here does not measure progress toward one. No guaranteed payment of z in (6), and no ES coverage beyond the independent classical exits. Ineffective, numerically vacuous as in THREE.

Review: Internal hostile cross-lab Opus. A–H ACCEPT-WITH-FIXES; I ACCEPT for the §1 correction. Reports and reviewed pins:

* `f4b35986b`: [A](../../data/z132/xreview/REVIEW_PUSH_OPUS.md) `deab8f89b`, [B](../../data/z132/xreview/REVIEW_PUSH_OPUSB.md) `b04bcae42`, [C](../../data/z132/xreview/REVIEW_PUSH_OPUSC.md) `4a17a8b56` checked §§0–4, including §1 line by line, §2 locks and supply (B: supply at sketch level), §3 MESH/THREE interfaces and §4 density and exits. Toy replays included minima, prefixes and Type I identities; A,C also checked t-orientations. Not a re-audit of the inherited analytic stack.
* `cf719fe83`: [D](../../data/z132/xreview/REVIEW_PUSH_OPUSD.md) `7fddcd43f`, [E](../../data/z132/xreview/REVIEW_PUSH_OPUSE.md) `20ad66cc5`, [F](../../data/z132/xreview/REVIEW_PUSH_OPUSF.md) `4f5fffc39` checked the §5 addition, §1 lock and tail interface, not the §§2–3 supply. D,F checked BV/moments at exponent or sketch level, E by hand; all replayed locks, D,F also the earlier exits. D,F identified the complete containment of the constructed populations in those exits.
* `da8854de0`: [G](../../data/z132/xreview/REVIEW_PUSH_OPUSG.md) `28898c20e`, [H](../../data/z132/xreview/REVIEW_PUSH_OPUSH.md) `9baeac6a8` checked §6 and its §0 edits line by line, §5 interfaces including disjoint supports (distribution at sketch level), with exact replays of identities, residual and quotient-two tests; not §§1–5 in full.
* `1a8d3708c`: [I](../../data/z132/xreview/REVIEW_PUSH_OPUSI.md) `5cc9b102c` accepted the Type II large-v repair flagged by A–F, checked all of §1 and its `k₁` interface, and replayed 210 gap-regime minima. No external input, asymptotic-scale or priority audit; edits after these pins not separately re-reviewed.

Triage: NULL (partial descent on a branch).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No split auxiliary t of class 3 mod 4 at an odd unit square. The terminal prime twist also uses p.|
|F2 numerator eight|The coefficient 4 is square; the displayed labels and parities are for 4 only. No prediction at 131,241.|
|F3 composites|Prime p in the twists and coprimalities. No prediction at 4545.|
|F4 restricted|Not a triple from (6). The classical §6 reserved-divisor condition fails at 409,2521,3361 (review G §2); no restricted-family conclusion.|

The pointwise criteria, including near squares, fix p. Their large counts are of unpaid minima. Averaging p in §§4–6 locates subfamilies; it does not supply a tied divisor at any prescribed p.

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

When `W=W₂` it is attained at full credit. In particular for `4∤d`, `(G,y)=1`, the exhibited lift minimizes. If y were even the exhibited II lift would not minimize: `F=d,u=y/2` gives I of debt ≤`y/2`.

**Proof.** Write `s=(y,S(G))`. The full-credit II lift with coefficient `G/s²`, gcd `d s²` and debt `y/s` works by the same (1). When `4|d`, write `d/4=g t²` with g squarefree. The I lift `F=g,u=t y` has debt `y/(y,4Gt)=W₁`, since `x/g=4Gt²`.

For any competitor at `z≤W` we have `p y²≡−4G (k)` by (1). Multiply its lift congruence by v and use `4Fav≡p (k)`, then multiply by `y²` in I or cancel p in II:

    I: k | y² v − 4G a z²,          II: k | v+a z².

In I equality gives `d y²=4F a² z²`, so `4|d`. In the preceding notation necessarily `F=g e²`, `e a z=t y` and `e a |x/g` since `Fa|x`. Thus `e a | (t y,4Gt²)` and `z≥W₁`.

* In I a nonzero difference has magnitude ≥k, so either `v≥k/y²` or `a≥k/(4G W²)`. In the former case `Fa=x/v≤C y²`, so `1+4Fa² z²≤1+4C² y⁴ W²<k` by (2), impossible.
* In II, `v+a z²≥k` gives either `v≥k/2` or `a≥k/(2W²)`. In the former case `Fa≤2C`, so `Fa² z² y²≤4C² W² y²<k` by (2). Multiplying the original II lift congruence by `y²` and cancelling 4 gives `k|Fa² z² y²−G`. Since also `G<k` by (2), this forces equality, hence `y²|G` and `W₂=1`.

In both remaining cases `a≥k/(4G W²)` (in II even `a≥k/(2W²)`), so `Fv²≤16 C² G² W⁴`. Multiplying the two congruences in v by `Fv y²` and using `x y²≡−G (k)` gives

    I: k | Fv² y⁴ + 4G² z²,          II: k | Fv² y² − G z².

Thus (2) excludes I and implies equality in II. Then `(y/(y,z))²|G`, so `z≥W₂`. This proves the lemma. ∎

A parametrization uses `m|p h+1` and `4hG=m+y²`, all positive integers. Then

    d=(ph+1)/m,       k=4Gd−p=(p y²+4G)/m,       k h=1+d y².         (3)

Require `k<p`; it is sufficient that `m>y²` and `4G<p`. If `m=p^{α+o(1)}, y=p^{β+o(1)}, h=p^{γ+o(1)}`, then `G≍m/h`, `k≥p y²/m`, `C≤m/(2y²)` since `k<p`. Hence `5α−2γ+2β<1` suffices for (2) with `W≤y`.

## 2. A prefix at a divisor of the inverse shift

Use `p` prime in `{1,121,169,289,361,529} mod 840`, `L=log p, w=log L, X=p^.05`. In §§2–3 denote the parameters m,d of (3) by `m₀,d₀` to distinguish MESH's `m=Pq` and THREE's bank size d. Assume

    m₀ | 5p+1,      m₀≡11 mod 20,      1024 X² ≤ m₀ ≤ p^.124.       (4)

No primality of `m₀`. We use `h=5` in (3). We will select the **same H** as in [MESH](../z131/MESH.md) §2, now required to satisfy

    32X<Pq=4H−1≤64X,     H≡3 mod 10,     (H,m₀)=1,
    G=(m₀+H²)/20,        t | p+4G²,       (G,(t+1)/4)=1,            (5)

with t prime in `(L⁸,L¹⁶]`, `t≡3 mod 8` (unrelated to §1's square-part t). These replace MESH's old t tests at H, which we do **not** impose. Here P is the profiled squarefree product split for `−p` in MESH with the precise growing partition and deletions of THREE §1; q is a split prime in `(Q,2Q]`, `Q=32X/P`.

**Locks.** At `k₀=(p+4G²)/t` the lift `F=1,u=G` has credit 1 since `t x₀=p(t+1)/4+G²`. This is a direct level and [CHARGE](../z129/CHARGE.md) §3 (2) applies with `R=G²` and debt G: the larger bound costs at most `p^{8·.124+o(1)}` against `k₀≥p^{1−o(1)}`. It is this `8·.124<1` requirement at `k₀` that sets the upper end of (4). At `k₁=(p H²+4G)/m₀` take (3) with `y=H`. Indeed `H<17X`, so `m₀>H²`, and `4G<p`. Here `d₀=(5p+1)/m₀≡2 (4)` and `(H,G)=1` by (5); §1 (2) follows from `5·.124+2·.05<1`. Thus `(1,G) → (Gd₀,H)` are unrestricted minima, `G/H≫X`. There is no need for H to be coprime to `d₀`.

**Supply for each P.** We show the proportion of split q satisfying (5) is `≫w^{-O(1)}`. First choose t additionally satisfying

    t≡1 mod 15,     (−p/t)=1,     ((m₀²+100p)/t)=−1,     t∤m₀.

Symbols with prime denominator in this display are Legendre symbols. These t have reciprocal sum bounded above and below by positive constants. Indeed `m₀²+100p≡5 mod 8`, is odd, prime to `5p` and its squarefree part cannot be 1 or 3. Thus its quadratic character has a ramified prime outside `2,3,5,p`; the first twist remains ramified at p. Apply the GRH log-weighted prime estimate `O(√Y log²(DY))` for conductor `D≤p^{O(1)}` to the two projections and their product in the fixed AP, and partial summation from `L⁸`; the `O(L)` prime factors of `m₀` cost `o(1)` reciprocal mass. For `z²≡−p mod t`, the two factors `−m₀±10z` have nonsquare product. Choose the square one and one of its two nonzero square roots as H mod t with `4H−1` a unit. Then `20G≡±10z mod t`, as required.

Condition q on `Pq≡11 mod 40`, equivalent to the class of H. This is a reduced class, costing a constant factor. The resulting split q are relatively uniform on units at any additional coprime modulus of size `p^{o(1)}` prime to p, with relative errors `p^{−.025+o(1)}` by MESH §2's GRH argument. For fixed t the chosen H class costs `1/(t−1)` in this model since `P` has no factors below `L^{10⁹}`. For the coprimality with `(t+1)/4` exclude `m₀+H²≡0 mod r` at each prime divisor r, all ≥7 by the t classes. Also exclude `H≡0` for every prime `r|m₀`, `r≤L²`; here 2,5 never occur. These primes are disjoint from t, from 40 and from P. When both exclusions occur at one r the latter already excludes the former. Hence for `r≥7` at most two of the `r−1` unit classes of q are excluded, and at 3 at most one of two. By Mertens through `L¹⁶` the survival product is `≫w^{−2}`.

For precision, use lower Bonferroni through an odd order just above `100w` in this union of forbidden events. The independent-model first omitted sum is at most `(O(log w))^j/j!` at that order j, negligible relative to the product. The common t choice multiplies these costs. There are `exp(O(w²))` terms, moduli and class counts at most `exp(O(w²))` since there are `O(L)` primes and each is `≤L¹⁶`. Thus the GRH errors remain negligible. For distinct t's discard the exclusions and bound the simultaneous orientation probability by `O(1/(t t′))`. By the second moment a proportion `≫w^{-4}` of the conditioned q works. To remove `r|m₀, r>L²` with `r|H`, a divisor of P cannot occur; otherwise q lies in one residue, costing `O(Q/r+1)` integers. To avoid a log loss here one can use the same GRH bound for `L²<r≤L⁴` (cost `O(1/r)` in proportion), then the trivial count for `r>L⁴`. The total proportion lost is `O(L^{-1})` by `O(L)` primes and the split-prime count `≫Q/L`. This proves (5)'s supply.

## 3. Four strict decreases

**Conclusion.** Subject to §0, at each sufficiently large p satisfying (4) the following Type II lifts attain unrestricted minima at the five selected direct levels, written as (credit, debt):

    (1,G) → (Gd₀,H) → (H,b) → (bs,c) → (cj,z),
    G/H≫X,    H>4b,       X<b<2X,       X/4<c<X/2,
    X L^−.005<z<2X L^−.005.                                          (6)

One gets at least `X L^−.391` distinct b and `X L^−1.80` distinct c, not a product count. Only the first arrow is added at the top; neither count nor the terminal z interval improves on THREE.

**Proof.** Keep exactly [THREE](../z131/THREE.md) §§1–2's parameters, in particular `B=D, D|b`, and MESH `g₀=1`. At each profiled P of §2 here the qualifying q have the same polynomial-in-w lower fraction as needed in MESH §2. Use its discrepancy bound on **all** the split q with `Pq≡−1 mod4` before imposing (5): losing `o(w^{-4})` of them is harmless, and it gives `≫2^J/B` roots b of `b²≡−4p mod Pq` in the required class and interval for each retained q, J the MESH quota total. This uses no conditional equidistribution of roots after the extra t tests. The level `(p+4H² b²)/(Pq)` is unchanged and the same CHARGE lock gives credit H and minimum b. For repeated b, q divides `b²+4p`, so only `O(1)` q and at most the MESH maximum-dyad weight many P per q; keep one t per q,P. Thus MESH (5), (1) and the deletion interface (4) hold for this new population (a fixed polynomial in w is harmless in the log errors). All the upper bounds there are unchanged since they are on the ambient progression. In particular we need not prove a joint determinant estimate involving `m₀` or t.

Now apply the assembly in THREE §2 from the incoming weight onward: MANY deletes by the same profiles on this progression, REACH's reverse bound discards bad c after passing to distinct b, and SIDESTEP supplies the terminal label. The existence of the old t at H is not used in any of these estimates; (5) here furnishes the two earlier levels instead. This proves (6). Stopping at b uses just MESH's supply and unweighted conversion (no deletion needed), hence also gives `≥X L^−.391` values there independently of the newer sign estimates. ∎

## 4. Branch size and limitations

Write `m,d` again for `m₀,d₀` of §§2–3. At each fixed hard residue a modulo 840 and large Y, take all primes `Y^.11<m≤Y^.12`, `m≡11 (20)`. For `Y<p≤2Y`, (4)'s size bounds hold eventually. The number of incidences at `p≡a (840)` is asymptotic to

    (Li(2Y)−Li(Y)) / φ(840) · log(.12/.11) / φ(20).

Indeed use the one reduced class modulo `840m` prescribed by `m|5p+1` and the class a. Bombieri–Vinogradov through `840 Y^.12` gives summably small errors, and fixed-AP PNT with partial summation gives the reciprocal sum. Each p has at most nine such prime divisors by size for large Y. Thus the lower relative density on these dyads is at least `log(12/11)/(9φ(20))`, not a pointwise guarantee.

**Earlier exits.** For any `q|5p+1` with `q≡−p (20)` put `N=(p+q)/20`, `s=(5p+1)/q`. Then [z127 WILD](../z127/WILD.md) §2.1 (5), Type I with `X=5,Y=1`, gives

    4/p = 1/(5N) + 1/(sN) + 1/(5spN).

At `p≡4 (5)` (classes 169, 289, 529 mod 840) take `q=m` itself, prime or composite. Thus **every** branch prime in these classes already pays. At `p≡1 (5)` (classes 1, 121, 361) use WILD §2: the shift is active since `χ_p(m)=(−5/m)=−1` by Jacobi reciprocity, also for composite m. Hence payment follows unless every prime factor of `(5p+1)/6` is `1 (5)`. This residual set has relative density zero in each class: already the `2 (5)` prime factors above 7 from §5.2 occur at relative density one by its BV second moment on the **whole** class. This proves zero relative density also within (4) by its positive lower relative density. No claim that the residual lacks other ES solutions.

**Open.** For varying h in (3), a root to `H²≡−m mod 4h` must still land at the desired H. Taking h comparable to m gains the length for a divisor search but leaves a square-root-sized target interval (since `H²<m`). Taking h well below H loses that length; for (4) we assume the divisor and use variation of H only after it has been selected. This bypasses rather than solves the transport of MESH's incoming weight through the c-selection. The loss `L^{−(2 log 2−1)−o(1)}` on passing to distinct b is still present.

## 5. Reusing the divisor, not the level

One m gives a complete graph on a set of divisors of d. The levels k and denominators x change, but ordering the debts is free. This is a divisor count, **not** a bound on unrestricted chain lengths. [RELAY](../z129/RELAY.md) §§1–3 already supplies a larger complete graph on polylogarithmic debts at almost all primes, even ending at one. [RANK](../z131/RANK.md) §§4–7, relative to Dirichlet GRH, gives any fixed number of power-factor decreases with **exact** previous-debt credit away from a power-saving exceptional set. Our §§5.2–3 ending at 3 are unconditional (BV), with credits that are multiples, not necessarily equal, and only positive lower proportion for the prescribed power gaps. The distinctions are a single common actual gcd at the full-credit minima, a growing list beyond every fixed polylog, and a pointwise test for attaching it to §3. These lifts use large roots and are not asserted compact.

### 5.1. Deterministic criterion

Take any **prime** `11≤m≤p^.124`, `m≡11 (20)`, `m|5p+1` at a sufficiently large hard prime p. Write `d=(5p+1)/m`. Then `6|d`, `4∤d`, since `p≡1 (24)` and `m>3`. Use the debts

    y=3a<√m,    a|d/6,    a≡1 (5),
    G_y=(m+y²)/20,    k_y=(p y²+4G_y)/m,    x_y=G_y d.             (7)

Since a is odd, `y²≡9 (20)`; also `(G_y,y)=1` by primality of m. Thus §1 applies with `h=5`. To check uniformly even at y=3, take `C≤m/(2y²), G_y≤m/10`. The ratio of the left side in (2) to `k_y≥p y²/m` is `O(m⁵ y²/p)=O(m⁶/p)=o(1)`. Hence each displayed II lift has unrestricted minimum y, credit `x_y` and **gcd exactly d**, with `u=d y`. All the k's are distinct and increase with y. Every y divides d. Consequently one can order **any** of these debts decreasingly and end at `3` (take `a=1`); the charge divides even the gcd at the next level. This is a complete graph on the displayed debts, not a way to create a new divisor of d. Each `x_y` has no ES completion: its minimum `y≥3` rules out a debt-one lift, necessary by [CHARGE](../z129/CHARGE.md) §3. At y=3, `G_3=(m+9)/20`; the multiplication by 9 cannot be removed by §1 since `3∤G_3` and `4∤d`.

If (4) also holds, **instead** of ending at 3 we may proceed from any part of (7) above `17X` to H in (5), then `b,c,z` as in (6). Indeed `x_H=Gd` and the gcd d is the same. No divisibility of H by the previous labels and no condition `H|d` are needed. This replaces the first `(1,G)` of §3; we do not append 3 to z.

### 5.2. Power-sized debts with an arbitrarily long fixed list of power gaps

Fix `j≥1`. On a positive lower relative proportion in **each** hard class, the y in (7) between `p^.051` and `p^.057` include `j+1` successive groups of `2^{(1+o(1))log log p}` distinct debts each, with j intervening decreases by factors `≥p^{.001/j}`. One may then end as in either option of §5.1. The constant depends on j; the onset is ineffective. The population constructed here is **empty after excluding §4's elementary exits**.

In `(Y,2Y]` take m prime as above in `(Y^.119,Y^.12]`. Require also distinct primes

    Y^.052<r₀≤Y^.053,       Y^(.002/j)<r_i≤Y^(.003/j)    (1≤i≤j),
    r_i≡1 (5),            m r₀ r₁...r_j | 5p+1.

These requirements have positive lower relative frequency. Sum incidences of unordered sets of the j smaller primes, so each product modulus occurs only once. The total modulus including 840 is `≤840Y^.176`; BV in the unique reduced class at each modulus and fixed-AP PNT as in §4 give the limiting incidence count per prime in the hard class

    log(.12/.119)/8 · log(.053/.052)/4 · (log(1.5)/4)^j / j!.

Here each prime r contributes `1/(r−1)` before summation; the j-fold mass is divided by `j!` with negligible repeats. This is a mean, not the proportion of distinct p. Each p has boundedly many choices depending only on j by the product bound and the fixed lower exponents. This gives the claim without requiring independence of primality at the different parameters.

The extra small-prime choices below hold with relative probability tending to one in the whole hard class, hence may be imposed here. Write `U=log Y`, `w₀=log U`, `Z_i=exp(U/w₀^i)`. Apart from `o(π(Y))` primes in the class, `5p+1` has `(1+o(1))w₀` distinct prime factors `7<r≤Z₈`, including at least three `2 (5)`, with their total product `≤Z₇`. Indeed for either set of primes (all or just `2 mod 5`), the first two moments of the count differ from those of independent hits with probabilities `1/(r−1)` by `o(1)`, by BV at `840r,840rs`, `r≠s`. The weights in the expansions are bounded, the number of copies per modulus at most two, and normalizing the main term by the actual prime count costs arbitrarily small inverse log powers by fixed-AP PNT. Thus the mean is asymptotic to `w₀` or `w₀/4` by Mertens in fixed progressions, variance `O(w₀)`. The mean sum of the logs is `O(log Z₈)` by the same calculation with weights `≤U`; use Chebyshev and Markov. This proves the assertions (one can allow count deviations `w₀^{3/4}` from the means).

These primes are disjoint from the anchors and divide `d/6`. Reserve three of residue 2; every subset of the others has a unique correction in the **number** `0,1,2,3` of reserved primes needed to make its product `1 (5)` (use them in fixed order). This gives `2^{(1+o(1))w₀}` distinct products B, all `≤Z₇`. For each `i=0,...,j`, take in (7)

    a=r₀ r₁...r_i B.

At fixed p and fixed anchors, the ratio of the smallest element of group `i+1` to the largest of group i is at least `r_{i+1}/Z₇≥p^{.001/j}`. Since j is fixed and `Z₇=Y^{o(1)}`, all y lie between `p^.051` and `p^.057`, hence below `√m` and above `17X`.

For `p≡4 (5)` the §4 identity uses `q=m`. For `p≡1 (5)` take two distinct reserved primes `r,r′≡2 (5)`. Each is 7 or 17 mod 20. If their residues differ, take `q=rr′`; otherwise take `q=mrr′`. In either case `q|5p+1`, `q≡19≡−p (20)`, again giving the §4 identity. This uses only the required primes, regardless of which B's are selected. It precedes the separate reservation in §6.

### 5.3. Almost all inputs with one common d

At relative density one in each hard class one can take `(log p)^{log 2−o(1)}` distinct y in (7) **above** `exp(log p/(log log p)⁵)` and end at 3, without imposing (4) or appending §3. Use the same small products B and instead require one prime m in `(Z₃,Z₂]`, `m≡11 (20)`, and one prime `r₀` in `(2 Z₅,Z₄]`, `r₀≡1 (5)`, both dividing `5p+1`. Each exists with relative probability tending to one: the same two-moment proof gives mean asymptotic to `log(w₀)/φ(20)` and `log(w₀)/φ(5)` respectively, and variance of the order of the mean. Now `a=r₀ B` works since `3 Z₄ Z₇<√Z₃`. The lower bound with p in place of Y follows from `log p−U≤log 2`. The same reserved primes give the §5.2 elementary payment on **every** input constructed here, so this population too is empty outside §4's exits. No estimate here forces a suitable m or large d-divisor on every input.

The exponent `log 2` is also an almost-all upper limit **for (7)**, since every y divides `5p+1`. Indeed at almost all such primes the total number of prime factors with multiplicity is at most `(1+o(1))w₀`. For distinct factors through `Y^.08` repeat the §5.2 moments (`840Y^.16` suffices); larger primes have bounded total multiplicity. For repeats the mean count of powers `r^i|5p+1`, i≥2, through `Y^.08` is `O(1)` by BV and `∑1/φ(r^i)<∞` over these prime powers (one can bound over all primes p before restricting to the hard class). Higher powers occur on a negligible set: each `r^i≤11Y`, `r≠5`, costs `O(Y/r^i)` integers, and the sum of `1/r^i` above `Y^.08` is `O(Y^−.02)` by convergence of `∑r^{−3i/4}` for i≥2. Apply Markov and bound the divisor count by two to the total multiplicity.

## 6. Paying separately and the residual cost of three

For a full-credit lift write `x=Fd`, `u=d z`, so that d is its actual gcd. Put `α=1` in II and `α=p` in I. Multiplying the congruence by `p/T` and using `4x≡p (k)` gives

    h=(1+α d z²)/k ∈ ℕ,       (4F h−α z²)d=p h+1.                  (8)

Here h is the **quotient**, not CHARGE's debt h or its price `Gu`. Every (7) uses `h=5`.

**A reserved exit (director's observation).** Both distribution statements §§5.2–3 still hold if we require also a prime `m′≡19 (20)` in `(Z₇,Z₆]` dividing `5p+1`. The same two moments used in §5.3 give mean asymptotic to `log(w₀)/φ(20)` and variance of its order, so this extra event holds off a relative `o(1)` in each hard class. It is disjoint in prime support from m and **every** y in the constructed lists, including 3. Thus `d′=(5p+1)/m′` is divisible by all these y. Use (3) at `h=5`, `y=1`, `G′=(m′+1)/20`: the level `k′=(d′+1)/5=4G′d′−p` is direct, and the lift with `u=d′` at `x′=G′d′` pays, at minimum one. It can follow 3 or replace it. The gcd has changed. This is simply the classical payment

    4/p = 1/x′ + 1/(5p x′) + 1/(5p G′).

This is a standalone instance of the first exit in [z127 WILD](../z127/WILD.md) §2. It works without any earlier level and adds no ES coverage; almost-all ES is itself classical. The distribution results already require the `2 (5)` primes for B, and this separate reservation requires `m′≡4 (5)`; **neither is possible on the residual set below**. The reservation does not follow from (4) alone and does not append a payment after z in (6).

**WILD's residual test in full-credit coordinates.** Suppose instead `p≡1 (5)` and all prime factors of `(5p+1)/6` are `1 (5)`. This is a relative-density-zero set (§4). At `h=5` the factor `e=20F−α z²` in (8) is positive and cannot be divisible by 4, since `5p+1≡2 (4)`. Hence z is odd and d even. At `z=1` the factor is `−1` or `−p mod 20`, in particular `4 mod 5`. But divisors of `5p+1` have residues only `1,2,3 mod 5` by separating 6. This is WILD §2's `4 mod 5` test, not a new obstruction. In I, `k=(1+pd z²)/5<p` forces `d z²<5`, leaving only the excluded `z=1`. In II, `e` is not divisible by 5; `z²≡1 (5)` is excluded by the same test. Thus `z²≡4 (5)` and `e≡11 (20)`.

Consequently the minimum among full-credit lifts of either type at quotient five is **3** whenever the shift is active here (some divisor `e≡11 (20)`); otherwise no such lift exists. Indeed take `m=e`, `y=3` in (3). Then `m≥11`, `G=(m+9)/20`, and `k=(9p+4G)/m<p` since `(m−9)p>(m+9)/5`. Separately, under §5.1's criterion at sufficiently large p, this debt three is attained by a lift that is **also an unrestricted minimizer at its level**. On this residual set all divisors of `d/6` are already `1 (5)` in (7), but there is no §§5.2–3 count of those below `√m/3`. Nothing here excludes a cheaper lift with another quotient or credit.

For instance, a change to quotient two **does** pay the preceding 3 whenever `(2p+1)/3` has a divisor `M≡7 (8)`: (3) works at `h=2`, `G=(M+1)/8`, `d=(2p+1)/M`, `y=1`, with `3|d` and `k=(1+d)/2<p`. Again this is a standalone classical identity, `4/p=1/(Gd)+1/(2pGd)+1/(2pG)`, independent of any previous debt. For this particular exit to fail the primes of `(2p+1)/3` must all lie in `{1,3}` or all in `{1,5}` modulo 8, since a 7 or a product of a 3 and a 5 would work. We have no contradiction between this requirement and the residual condition at five.
