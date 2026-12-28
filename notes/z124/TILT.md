# TILT — simultaneous divisor exclusions at a minimum odd return

## §0

Result: Two arbitrary odd-depth cuts can be joined across two switches exactly by testing **two** integers in the **same** pair of residue classes. On every return of winding r, every odd split `s+s′=4r−2` has a (7) hit on one small-label shuffle (§4). At the unrestricted minimum odd winding this is the first such depth sum for odd outputs. Minimizing the sum of the two end labels there forces simultaneous misses under every proper independent divisor shrink. If the optimizer has a straight hit, then `gcd(g_L,g_R)=1`; a crossed hit instead excludes every nontrivial divisor of the joint prefix content congruent to 1 modulo **either** central factor (3361 distinguishes these laws, §5).

Label: PROVED rel. [EISEN](../z114/EISEN.md) §§5,6,8,10 for the based cone, existence, winding and payment; [SPLICE](../z120/SPLICE.md) §1 for normalization; [SWITCH](../z121/SWITCH.md) §1 for no-wrap at actual switches. The algebra and estimates below are elementary. CERTIFIED: §5's 3361 minimum-sum check (single Python engine, independently replayed by Opus).

Scope: All positive based returns at a fixed prime `p≡1 (4)`, including both orientations and either sheet. No requirement of Fricke symmetry, a prescribed center, a cheaper donor, or a previously successful tilt. A family of necessary conditions, not a proof of an earlier successful test, Type II or ES. No claimed numerical improvement to the winding bound.

Review: cross-model [Opus 5.5 §§1–5](../../data/z124/xreview/REVIEW_TILT_OPUS.md) at `ceb56cf34` on `ea69f5f36`, **ACCEPT-WITH-FIXES**; F1–F7 addressed. Hand audit and independent finite checks including 1,412 closed pairs, 4,100 split hits, scaling, recentering, (5), (7), (8) and the 3361 replay. No independent audit of EISEN realization, SWITCH no-wrap, the chart rotations, ★ status or priority; no prime with global `r>1` tested. The fixes concern notation, scope and proof glosses, not a change of theorem.

Triage: NULL (structural lemma for descent)

STATUS delta: none

| Screen | Check |
|---|---|
| F1 odd squares | The odd input needs the nontrivial sheet character, EISEN (5). The algebra alone supplies none. |
| F2 numerator 8 | Width two in each tape gives 4. No requirement of an even Type II multiplier, hence no transport at 241; 131 outside the prime class. |
| F3 composites | The supply of odd paths uses the prime graph. Even an odd path plus these algebraic tests is not enough: 4545 has positive winding three and no Type II (EISEN §9). |
| F4 restricted | Winding one decodes full Type II, not just ★ or `II₁`. The crossed-only example at 3361 is outside both. |

No average over p, passage from a generated subgroup to a divisor set, or inference from a fixed family of shifts. The two integers are `(a+c)/2` and `p+ac`, with the actual selectors modulo `2 lcm(a,c)` in §3. These classes can be as sparse as one candidate. The positive assertions are simultaneous restrictions on an optimizer and the availability of short *labels*, not on how many successful factorizations occur at one turn.

## 1. The complete rectangle of switches

Use normalized positive tapes F,G from SPLICE, starting and ending at A, with

    A=[1,0;2,1],  B=[1,−2;0,1],  D=diag(p,1),  J=[0,1;1,0],
    D F = (J G J) D.

Each list alternates, starting A. **Digits are doubled powers** `a_i,b_j≥2`, even. The two numbers of switches are n,m, both even, so the lists have `n+1,m+1` digits. The winding is `(n+m)/4`. Write K for the negative continuant (diagonal digits, adjacent entries −1, empty value 1). On `0≤i≤n, 0≤j≤m` put

    E_ij = K(a₁,…,a_i) K(b₁,…,b_j) − p K(a₂,…,a_i) K(b₂,…,b_j),     (1)

where the deleted-first term on an empty list is **zero**. We use every cut after i,j *complete runs*, not necessarily a feasible retiming. The next powers are still free on both tapes. At depth `s=i+j` the label and neighbors are

    d=E_ij,   x=E_{i−1,j},   y=E_{i,j−1},   z=E_{i−1,j−1}.

Start with `(d,x,y,z)=(1,0,0,−p)` and extend by the same continuant recurrences, including at the boundary. For example `E_{−1,j}=p K(b₂,…,b_j)` for `j>0`. The rules are

    xy−dz=p;
    f digit b:   (d,x,y,z) → (bd−x, d, by−z, y),                     (2)
    g digit b:   (d,x,y,z) → (bd−y, bx−z, d, x).

These follow by multiplying `[y,z;d,x]` on the right by `[b,1;−1,0]` or on the left by `[0,1;−1,b]`. Indeed in the relative chart `(J G_j J)⁻¹ D F_i`, for F,G prefixes, rotate the f chart by `S=[0,−1;1,0]` on the right when i is even, and the g chart by S on the left when j is odd. This makes the next powers vertical in both charts; the resulting matrix is `[y,z;d,x]` projectively, by the same two update rules starting from `D S`.

**Positivity and reversal.** At `(n,m)` we have `d=1`, `x=a_{n+1}`, `y=b_{m+1}`. In fact (1) there is `|F₂₂ G₂₂|−p|F₁₂ G₁₂|=1`, by the two-tape equation, determinant and continuant signs (both columns of F have the same strict sign). After the last two digits the rotated chart must be projectively `[0,1;−p,0]`, giving the two zero neighbors, hence the stated x,y. All entries d in the rectangle are positive. For positive i the ratios `K(a₁,…,a_i)/K(a₂,…,a_i)` strictly decrease with i by the negative continued fraction, and similarly for j; use the last corner and the positive axis values. Also `p∤d` throughout **for complete-run prefixes of actual returns**, relative to the no-wrap rule of [SWITCH](../z121/SWITCH.md) §1: each undeleted nonempty prefix continuant is the absolute changed bottom entry of its tape at a switch. Vanishing modulo p would put the next letter at a common slit (after A this is B at the O label, after B this is A at the E label; exchange tapes first for G). For formal or rescaled prefixes we impose the unit hypotheses separately, in particular `p∤ac` in §3.

Reading both lists backwards gives the rectangle `E_{n−i,m−j}`. This follows by the same recurrences and the four starting entries `1,0,0,−p` just identified at the far end. In particular at the complementary cut the two neighbors are `−x,−y` modulo `2d`.

**Closure without retiming.** Conversely start at the initial state, follow (2) with positive even digits, require positive d, and reach `d=1` at even i,j with `i+j>0`. Then x,y are positive even: parity follows by recurrence; a changed neighbor is d or `(p+d' y)/d` on an f step to `d'`, and analogously on g. Both tapes have been used since a nonempty axis continuant exceeds 1. Append x,y as the two last digits. The final rotated matrix is `[0,1;−p,0]`, hence the actual two-tape equation (the lifts have diagonals 1 modulo 4). The positive pair is realized in the ordinary graph by EISEN §10. The even/even test is important: an odd/odd arrival with `d=1` would have the wrong terminal portal.

More generally, two positive prefix pairs with the same d, matching i and j parities respectively, and neighbors `(x,y)` and `(X,Y)` can be joined with **one central digit on each tape**, using the second pair backwards, iff

    x+X ≡ y+Y ≡ 0  mod 2d.                                          (3)

Here and below use nonzero total depth. The digits are `(x+X)/d,(y+Y)/d`, necessarily positive. Indeed they give neighboring entries X,Y on the far side of the split and diagonal `(XY−p)/d` by determinant. Thus the array continues as the reversed second array, giving the terminal condition above. Conversely reversal forces these values. The argument works for arbitrary formal prefixes with positive rectangles and positive neighbors at nonzero depth. At a given cut with positive d the prefix rectangle is automatically positive by the ratio argument. No physical meeting was assumed.

The state `(d,x,y mod 2d,i mod 2,j mod 2)` therefore suffices to substitute a prefix at a return cut. A coincidence on **any two global minimum odd returns** at depths differing by a nonzero multiple of eight is impossible: substitute the shallower for the deeper, saving an even winding. This uses all formal cuts, not only common physical segments. Any rescaled prefix that fits can be used as the shallower one. At `d<2√p` one can even see an actual cell of the original path associated to the state. In the rotated charts the point `−x/d+i√p/d` has image `y/d+i√p/d` (here i denotes the imaginary unit). Both heights exceed `1/2`. Recenter by the nearest integers to `x/(2d), y/(2d)` **more powers** respectively. There is no tie by opposite parities of d and its neighbors. These counts lie in the two next runs by positivity or the terminal zeros. Both recentered points are interior to the standard quadrangles; this is a feasible cut by generic geodesic realization. Equal oriented states give equal recentered matrices by the determinant. No assertion that all these recentered cuts are simultaneously ordered.

## 2. What the whole scale orbit does

For the prefix pair use `g,h` for the two gcds `g_A,g_B` of [ORBIT](../z123/ORBIT.md) §1, on **undoubled** powers (plain “g tape” still refers to G). Multiply the f A and g B powers by t and the other powers by `1/t`. Precisely the scales `t=T/g`, `T|gh`, give integral prefixes when both gcds are present. On an empty second group use all positive T instead. Under scaling, (1) is multiplied by

    t^([i odd]−[j odd]);                                             (4)

this follows also by (2). The rule includes the two neighbors, with the same parity convention at −1. Thus it preserves the signs on the entire rectangle.

For **even** positive depth the label d stays fixed. Join the prefix to its tape exchange backwards, with the two scales independently chosen *before* exchanging. If i,j are odd, write `x=2h u, y=2g v`. If i,j are even, write `y=2h u, x=2g v`. The divisibilities follow from (4) using the extreme scales. Then, at `p∤d`, some scaled join (3) works exactly when

    d | gh u + W v    for some W | (gh)².                           (5)

Indeed in the odd/odd case the neighbors at `t=T/g` become `2gh u/T,2T v`, and the other copy uses `T'` with the two entries exchanged. The even/even case interchanges the roles. Since `xy≡p mod d`, `gh` is prime to odd d. Clearing factors gives the same test on both tapes with `W=TT'`; all divisors of the square occur. This varies **both** terminal digits after the cut. In contrast ORBIT (2) deals with an already fixed tilt at the input cut itself. The cost here is `s/2`. In particular (5) at `s=2`, odd/odd, is still a tied divisor condition for the first offset.

At **odd** depth normalize by tape exchange to i odd, j even. Write the state `(a;x,y)`, `a=d` even, `x,y` odd, keeping residues modulo `2a`. Now (4) gives the different rule

    (a;x,y) → (a T/g; x,y),     T | gh.                            (6)

The two actual neighbors are unchanged, not just their classes. Also `xy≡p mod 2a` since z is even. For all `p∤a` these residues are units; either determines the other. We use (6) only with positive even new labels prime to p. In particular *every* shrink `a→a/α, α|g` is available. If desired allow every positive T at depth one, where `a=2g`; this simply discards the original initial power and is not independent supply.

## 3. Two-step splice: the same selectors on two integers

Let two forward odd-depth states as above be

    A=(a;x,y),   C=(c;X,Y),   at depths s,s′,    p∤ac.

Here A denotes a state, not the shear. Use the second prefix backwards at the far end, optionally exchanging its tapes. The two **additional switches** are two applications of (2) after A, followed by (3). There is such a splice iff one of the following two common classes contains a positive divisor q of **either** N or P:

    q ≡ −x mod 2a,    q ≡ −X mod 2c;        or
    q ≡ −y mod 2a,    q ≡ −Y mod 2c;
    N=(a+c)/2,                  P=p+ac.                             (7)

A hit forces `s+s′≡2 mod 4`: closure in §1 gives an actual return with `s+s′+2` switches, a multiple of four by the EISEN §6 switch count. Its winding is `(s+s′+2)/4`. A hit does not presuppose any donor. It gives a positive output with both exterior word pairs kept up to the stated exchange and independent rescalings, even when the prescribed input cuts are not cells.

**Proof.** For the first selector, the first step is f with digit `(q+x)/a` so the new label is q. Its two neighbors are `a,(p+q y)/a`. If the second step is f again, reaching c takes digit `(c+a)/q`, a positive even integer exactly when `q|N`. The new f neighbor q must equal `−X mod 2c` for (3); the g neighbor then automatically equals `−Y` by the unit relation. This is the straight join.

If the second step is g, reaching c takes digit `(q'+y)/a` with `q'=(p+ac)/q`. Necessarily `q'` is integral, and conversely when `q|P` we have `q'≡−y mod 2a`, since `ac≡0 mod 2a` and `xy≡p mod 2a`. Now the two neighbors are `q',q`; exchange C to restore matching parities. Again the mate congruence follows. This is the crossed join. The second selector is the same proof starting with g, then either g or f. The two digits of (3) are added afterwards. This proves both directions. In a crossed hit, the complementary divisor `P/q` works on the other selector. ∎

Thus either both common classes are incompatible, or both are compatible with representatives `u,v` in `[1,M]`, `M=2 lcm(a,c)`, satisfying `uv≡p mod M`. Compatibility is `x≡X mod 2 gcd(a,c)`. The straight test is just `u|N` or `v|N` since `N<M`. For `P<M²` the crossed test reduces to

    κ=(P−uv)/M ≥ 0,       u|κ or v|κ.                              (8)

Indeed `κ=h₁ v+h₂ u+M h₁ h₂` for nonnegative integers `h₁,h₂`, at least one zero in this range. Conversely a representation with one zero works. This distinguishes the actual factor condition from mere compatible congruences, even at large combined modulus.

## 4. One small-label shuffle on every return

Write `L=4ν=n+m`. A shuffle means a monotone path from `(0,0)` to `(n,m)` in (1), adding one run at a time; it need not describe the chronology of actual slit crossings. Minimize the sum of its labels, denoted `d_0,…,d_L` in order, so `d_0=d_L=1`. At each interior index with neighbors `a,c` and current label b we have

    straight:   a+c≥2b;        mixed:   b²≤p+ac.                     (9)

The first follows from the doubled digit, the second by interchanging two unlike steps, which gives the alternative label `(p+ac)/b` by the adjacent determinant identity. Now `|d_i−d_{i−1}|<√p`. In fact any increase `b−a=δ≥√p` would continue by at least δ on **either** type of step: in the mixed case `c≥(b²−p)/a=b+δ+(δ²−p)/a`. This contradicts the final 1; reverse the argument for decreases. Thus `b²−ac≤p` on straight steps as well, by `b≤(a+c)/2` and `|a−c|<2√p`.

With `θ=π/(L+2)` it follows simultaneously that

    d_i ≤ f_i = √p sin((i+1)θ)/sin θ.                               (10)

Indeed `f_i²−f_{i−1} f_{i+1}=p`. If the maximum of `d_i/f_i` were `R>1`, it would be internal, giving `d_i²−d_{i−1}d_{i+1}≥R²p`. This proves (10). In particular first and last odd-depth labels are below `2√p` and have the physical interpretation of §1. At the odd minimum (10) is `O(r√p)`; the subpower bound of [FREEFORM](../z123/FREEFORM.md) §§6–11 can be used but supplies no uniform constant as the exponent shrinks.

## 5. Joint failure and a secondary minimum

Let r be the **global** odd minimum at O. The following apply also to a hypothetical failure `r>1` (whether or not Type I holds).

* For **every** pair of odd depths `s,s′≥1`, `s+s′≡2 mod 8`, `s+s′<4r−2`, both lists in (7) miss both selectors on every pair of prefix states, including all rescalings (6). This includes different returns and arbitrary formal positive prefix rectangles, with `p∤ac`. Likewise (5) fails at all `s≡2 mod 4` below `2r`. For `r=3` the first prohibition has only `s=s′=1`; do not count the many realizations of this test as independent chances.
* **Without minimality**, on every return of winding r, at **every** pair `s+s′=4r−2` of positive odd depths, (7) has a hit with `a≤f_s,c≤f_{s′}` from (10) at `L=4r`. Indeed take the shuffle there up to s, its last s′ steps backwards from the reverse pair, and the intervening two steps. The normalization exchanges either tape pair if necessary. Thus the small states with these joins are simultaneously present on the same shuffle. Global odd minimality is needed only to make `4r−2` the first admissible sum for odd outputs.
* **Pressure at equality.** For any one such pair of depths, now minimize `a+c` over all admissible joins (7) there. This minimum exists and `a+c≤f_s+f_{s′}`. It can equivalently be taken over the indicated cuts on all unrestricted minimum odd returns by §3. There need not be one optimizer for all pairs of depths. At any sum optimizer write `g_L,g_R` for the left and right gcds g in (6). For **every** `α|g_L, β|g_R`, `(α,β)≠(1,1)`, the two integers

      (a/α+c/β)/2,                 p+ac/(αβ)                         (11)

  must both miss **both** selectors, now modulo the *weaker* `2a/α, 2c/β` with the same actual neighbors. Otherwise (6) and (7) contradict minimality of `a+c`. More generally (6) forbids even mixed enlargements and shrinks whenever their sum drops. Only the sum minimum is used in (11)–(13); no tie-break on q is needed. This is a changed-cost argument within the original prime and winding, not an assertion that the new word has the same midpoint.

There are simple tests on the *existing* factors of the two unshrunk inventories. For every straight hit q at the minimizing labels,

    α ≢ β mod q          except at (α,β)=(1,1).                     (12)

In particular **if the sum optimizer has a straight hit**, then `gcd(g_L,g_R)=1` (otherwise take equal nontrivial divisors). This need not hold for a crossed-only optimizer, as at 3361 below. For every crossed hit `q q'=p+ac`,

    no divisor >1 of g_L g_R is 1 modulo q or modulo q'.           (13)

Indeed for (12) we have `q|a+c`, and q is an odd unit against a,c by the selectors. Equal residues preserve `q|a/α+c/β`, while the selectors still hold. For (13) every divisor can be written `αβ`. A residue 1 preserves divisibility of the second number of (11) by that factor q or q', and the corresponding selectors persist. This proves both claims. In particular the prime factors with multiplicities of `g_L g_R` have no nonempty subproduct 1 in *each* of the two unit groups in (13). This is only a necessary condition, not a converse to (11). The distinction between (12) and (13) matters.

**3361 check.** Here `r=1`, `s=s′=1`, hence `a=2u,c=2w`, `x=X=1,y=Y=p` and contents u,w. The least `u+w` is 30. At `(u,w)=(1,29)` the straight hit is 3, and the crossed hit is `3·1159`. At `(5,25)` only `39·99=3361+4·5·25` hits, crossed; indeed `99≡−1 mod 100`. The corresponding tapes in undoubled powers are `(5,5,34),(170,1,25)`. Here the two contents have gcd 5, so the straight gcd conclusion cannot be imposed at every minimum of the *sum*. Direct check of all sums through 30:

```sh
(ulimit -v 680000; timeout 12 uv run --offline --no-project python -B - <<'PY'
from math import lcm
p=3361
for u in range(1,16):
 for w in range(u,31-u):
  M=4*lcm(u,w)
  for n in (u+w,p+4*u*w):
   for q in range(1,n+1,2):
    if n%q==0 and q%M in ((-1)%M,(-p)%M): print((u,w),q,n,n//q)
PY
)
```

**Gap and next test.** At a prescribed prime the balanced shuffle and equality constraints are positive information before any payment. A specific missing input would be a descent on the *middle* `s=s′=2r−1` in §5: for `r≥3`, prove that some pair there minimizing the sum either admits a strictly improving refactorization with the two shorter or reallocated labels from (6), or admits an eight-switch bypass elsewhere via (7) on the same minimum family (or a Type I exit). The first alternative cannot stand alone without excluding content-one prefixes; if both gcds in (6) are one, even the full scale orbit is trivial. On a given return the bypass uses the two exterior prefixes surviving deletion of ten consecutive switches, reinserting two. Just taking a different label below `f_s` is not a splice. I cannot force the simultaneous arithmetic obstruction (11) to conflict with the earlier misses, including at `r=3`; neither the height estimate nor a quadratic sign controls the actual divisors.
