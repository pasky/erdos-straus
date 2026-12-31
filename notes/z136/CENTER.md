# CENTER — isolating high words before reaching an unweighted X launch

## §0

Result: The full pivot orbit of an ordinary doubled vertex meets **3, 4, 7, 8 or 11** such vertices, or infinitely many in the unweighted X case; §5 classifies them. Payment occurs iff there are 11 vertices, or infinitely many with 8 weighted vertices. No doubled Y reaches even a failed unweighted X. By a cubic height gap (§2), on the supplied orbits of §3, leaving by rational edits costs height at least `x^(1/3−o(1))` as grade grows, even interleaved with arbitrary pivots (§6).

Label: PROVED (elementary, relative to [z112 RAW §14](../z112/RAW.md), [z113 HSUPPLY §§1,7–8,10](../z113/HSUPPLY.md); Dirichlet and quadratic reciprocity for the choice of seed in §3). The Y source is [PORCH](PORCH.md) §1 (`b6cbf635e`); §3 re-derives the recurrence used here, so this is attribution only. No priority claim.

Scope: Edits of the indicated word ratio through doubled vertices at the same prime; arbitrary share pivots between edits in §6. Not arbitrary rational resplittings, edits of unmarked slot ratios, or a bound on the number of unweighted launches. No production of such a launch at every prime and no conclusion about ES outside the stated payment tests.

Review: Cross-lab [Opus A](../../data/z136/xreview/REVIEW_CENTER_OPUS.md) `8a3efb29c` and [Opus B](../../data/z136/xreview/REVIEW_CENTER_OPUSB.md) `a606b21ed`, both ACCEPT-WITH-FIXES on `1932245fe`. Both hand-checked §§1–6 and the §7 example, independently replayed selected §3 seeds and bounded orbits, and checked §2 pairs. A: 165,564 pairs; §5 census through `x=300` at `p=5,13,17`, 250 at 29, payment check on 279 orbits, §4 to depth 5. B: §5 census through `x=40` at `p=13,17,29`, 30 at 37, depth-7 pivot checks; payment and 19,884 pair checks at 13,17. Neither numerically tested the `n=0` X₀ row or large-x isolation, nor re-audited the inherited RAW/HSUPPLY proofs or priority. Both flagged the §6 weighted ratio estimate; corrected below, post-review edits not re-audited.

Triage: BARRIER-SCOPED.

STATUS delta: none.

## 1. Exit and missing input

Fix a prime `p≡1 (4)`. For positive integral x and a positive integral label R write `m R=4x−c` with

| face | m | c | ordinary budget |
|---|---:|---:|---:|
| X | 1 | p | `px` |
| Y | p | 1 | `x` |
| S | 1 | 1 | `px` |

A positive rational word `w=u/v` in lowest terms requires `R|u+v`. An **ordinary doubled vertex** requires `uv` dividing the **square** of the ordinary budget (including `p²` on X and S). On every face the one-copy test `uv` dividing the ordinary budget gives ES: split `R/budget` after the first denominator `x,px,px` respectively by the two denominators `budget·(1+w)/R`, `budget·(1+1/w)/R`. Here `R/budget=4/p−1/(first denominator)`. The label may itself preclude a hit by size; no search bound is needed below.

At X, **unweighted** means we only use x. The target launch is

    R = 4x−p > 0,     R | u+v,     uv | x².

[RAW §14](../z112/RAW.md) makes the orbit threshold exact: `H=x·gcd(uv,x)/(uv)>p/4` suffices for Type II at H, and is necessary for payment under the two reflections. There is no Type I alternative in the full pivot orbit ([HSUPPLY §10](../z113/HSUPPLY.md)). This does not hold for weighted X. The p-unit and normal form in HSUPPLY §1 give

    p∤x,     u=a q²,     v=b r²,     x=abJ q r,    H=abJ,
    F=(u+v)/R,     a q²+b r²+pF = 4abJF q r.                      (1)

In particular the unweighted issue precedes threshold control: the plentiful weighted sources are not launches of (1). We tried transferring the word itself, its nearby rational multiples, or just the integrality of a single slot under pivots. Two separate obstructions follow.

**Notation.** In §2 `B,U,V,T` are an edit gcd, two least square roots and an edit quotient, not the coefficients or letters and share sum of §§3–6. In §3 `K=p^b+l` and n counts updates; in §5 n counts marked positions and `b,z,d` replace `c,t,l` of HSUPPLY (10) and its exit. Section 6 uses the §3 seeds in the §5 coordinates.

## 2. A height gap for editing the actual ratio

A **vertex** consists of the face, positive label and word. For this section enlarge the doubled budgets on *all* faces: write `u₀,v₀` for the p-free parts of u,v and require only `u₀v₀|x²`. Thus even arbitrary p powers are allowed in a target, but they count in the height of the edit. The proof does not need `p∤x` at the target. For a source with `p∤u+v` put

    G=(u+v)/R,    D=x/√(u₀v₀) ≥ 1,     Z=DG ≥ 1.

**Theorem.** For any other vertex with ratio `(d/e)w`, `d,e` positive coprime integers, `h=max(d,e)`,

    x ≤ 9 p⁴ Z³ h³.                                                 (2)

This applies also if the label or word is retained but the vertex changes. One can identify reciprocal words by taking either orientation. In particular no chain through these vertices can leave the source by edits strictly below `(x/(9p⁴))^(1/3)/Z`, even if later steps would have no such restriction. Compare the exact-word tests with restricted label ranges in [BRACE §1](../z135/BRACE.md); (2) uses no coprimality between the labels.

**Proof.** Write `x′,R′,m′,c′` for the new data and `d₀,e₀` for the p-free parts of d,e. Put

    E=gcd(e₀,u₀),    B=gcd(d₀,v₀),      g=EB=gcd(d₀u₀,e₀v₀),
    T=(du+ev)/R′.

The formula for g uses the two coprimalities. T is an integer multiple of g, since the *reduced* numerator plus denominator must be divisible by `R′`. The new budget gives

    x′ ≥ √(u₀v₀ d₀e₀)/g ≥ √(u₀v₀/g),      g≤d₀e₀≤h².                (3)

If `x′≤p/2` then `√(u₀v₀)≤ph/2`, which proves (2). Otherwise `4x′−c′≥2x′`. Since `m(u+v)<4 Z √(u₀v₀)`,

    m c′ T ≤ m c′ m′ h(u+v)/(2x′) ≤ 2p h Z √g .

Compare the two row equations. The difference

    L_u = m c′ T−m′ c G e
        = 4m x′ T−4 e m′ x G−m m′(d−e)u

is divisible by the least integer U whose square is divisible by `u₀ E`. Indeed `u₀ E | u₀²`, `u₀ E | (e x)²`, and `u₀ E | (x′ g)²` because `u₀v₀d₀e₀ | (x′g)²`. This **extra E**, before taking the square root, accounts for the benefit of cancellation in the edit. Likewise `L_v = m c′ T−m′ c G d` is divisible by the corresponding V for `v₀ B`.

If neither vanishes, then

    √(u₀v₀ g) ≤ UV ≤ |L_u L_v| ≤ (3p² h Z √g)².

Here `m′c` can be `p²` (X to Y). Thus `x≤9p⁴ D Z² h² √g`, proving (2). If only one vanishes, say `L_u=0`, then `√v₀ ≤ |L_v| ≤ p² G h`. But `u₀+v₀≤u+v<4 Z √(u₀v₀)` implies `√(u₀v₀)<4 Z v₀`. Hence `x<4p⁴ D Z G² h²≤4p⁴ Z³ h²`. The other case is symmetric.

If both vanish, `d=e=1` and `m c′ T=m′ c G`. Since `p∤u+v`, both G and T are p-units. The three values of `ν_p(m/c)` are distinct, so the faces agree and `T=G`. This is the original vertex. ∎

**Application to X.** For (1), `p∤u+v` by HSUPPLY §1: `(uv/p)=−1`, whereas `u≡−v (p)` would give sign +. Here `Z=FJ√(ab)` is invariant under the two reflections and `Z<p²`. Indeed at a minimum `x≤2p/3` by RAW, and `R≥3` gives `Z=xF/√(uv)≤x(uv+1)/(3√(uv))≤2x²/3`. Thus at *each* unweighted X vertex every different vertex requires `h≥(x/(9p¹⁰))^(1/3)`, even if the new word may spend p, both labels are composite and there is no upper cutoff. This bound does not separate words in the reduced range. More generally (2) is a generic bound for `p∤u+v`, not a sharpness claim for the exponent `1/3`: high vertices on this same walk are isolated under small edits but reachable for free by pivots. Section 6 uses that **all** ordinary doubled vertices in each supplied orbit are high with controlled Z. A direct rewrite to any known target `w′` costs `ht(w′/w)≤ht(w′) ht(w)<4Zx ht(w′)`, where ht is the larger reduced letter.

## 3. Application from the supplied side, including small grades

Let `b=2` ([PORCH](PORCH.md) §1, `b6cbf635e`) or `b=1` (HSUPPLY §8). Choose a prime `l≡3 (4)` with `(l/p)=−1`; there are arbitrarily large ones by Dirichlet. For any odd `i≥3` with `l|p^i+1` set

    C=(p^i+1)/l,      K=p^b+l=4J.

Such i are unbounded by Euler’s criterion and reciprocity. To specify exactly which roots are used, start at `(A,B,s,t,j)=(1,C,1,1,i)` with

    A s²+p^b B t²+p^j = C K s t,        AB=C.

While `j>b`, use

    r=(BK t−s)/p^b = (B t²+p^(j−b))/(A s),
    (A,B,s,t,j) ← (B,A,t,r,j−b).

The first numerator is divisible by `p^b` by the displayed equation and `p∤As`; the other expression gives positivity and `p∤r`. Substitution preserves the equation. At `j=1` make one further change of the four letters with

    r=(BK t−s)/p = (p^(b−1) B t²+1)/(A s).

It is integral by the same reasoning. For `b=1` it is p-free because here `B=C` and `(−C/p)=−1`; for `b=2` this is immediate. Throughout, `(As,Bt)=1`: reducing the first expression for the new root at primes of `Bt` preserves this. The corresponding identities are

| b | face | u,v | label |
|---|---|---|---|
| 2 | Y after the last change | `A s², B t²` | `R=u+v=(4x−1)/p` |
| 1 | X before the last change | `A s², p B t²` | `R=u+v=4x−p` |
| 1 | S after the last change | `A s², p B t²` | `R=u+v=4x−1` |

Here always `x=CJst`, `u₀v₀=C s²t²`, `G=1`, `Z=√C J≤p^(i+2)`. These are vertices for the actual doubled budgets. The sums are p-units in the weighted cases; for Y, `u v=C(st)²` has negative symbol and `−1` is square at p.

**Quantitative obstruction.** Put `n=(i−1)/b`. All three sources have

    x ≥ p^(2(i−b)⌈n/2⌉),        h ≥ (x/(9p^(3i+10)))^(1/3)           (4)

for every change to another vertex as in (2). In the first n updates the new r is strictly larger than t since `s≤t` and `K>p^b+1`; on odd updates `B=C` gives `r≥p^(i−b)t` by `CK=p^b C+p^i+1`. The final update is increasing as well. For Y both final roots are therefore at least `p^((i−b)⌈n/2⌉)`. For b=1, n is even, so also the pair before the last update meets this lower bound. Now use (2). In particular `h≥x^(1/3−o(1))` as `i→∞`, uniformly in p and l. This is a lower bound before reaching even a failed unweighted X vertex, not just a comparison with an integral triple. It also excludes first moving within or between the weighted and Y supplies by such small edits.

**No transfer of the identical PORCH word at any grade.** At `b=2` write `C=a U²` with a squarefree. Let `M=a U s t`, the least integer with `uv|M²`, and `L=JU` so `x=ML`. We have `4M>p(L+1)`: before the last update `t≥C+p^(i−2)≥p+1`, and the last r is at least `(K−1)t/p>K`. Thus the product of the final two roots exceeds `pK`.

At any other occurrence of the very same word, `M|x′` since `p∤M`. Write `T=(u+v)/R′`. Then

    p c′ T ≡ m′ mod 4M,    0 < p c′ T ≤ c′m′(4ML−1)/(4M−c′) < 4M,

using `p(u+v)=4ML−1`, `4M>p(L+1)`, `c′m′≤p`. Hence `p c′ T=m′`, possible only for the original Y with `T=1`. This uses neither a common-label assumption nor coprimality of the two labels. It does not say that the same Y budget has no different successful word.

## 4. A separate one-slot obstruction to centering

For a positive rational triple `4/p=Σ 1/X_j` write `p/(4X_j)=u_j/T` with positive primitive share numerators and `T=Σu_j`. A pivot exchanges one share with the sum of the other two, preserving their ratio. Before renormalization it replaces `u_j` by `(T−u_j)²/u_j`. Use [HSUPPLY §§7,10](../z113/HSUPPLY.md) with its labels (8): at the states here `u_j=p^{e_j} a_j R_j²`, `T=4a₁a₂a₃ J R₁R₂R₃`, and the root `R_j` is the part prime to p of the denominator of `X_j` in lowest terms.

In the full pivot orbit of **any** (1), paid or not, consider a state with share valuations `0,i,j` at p, `i,j>0`. The root at the unit share is always **at least three**. More precisely it is

* `k=4x−p≡3 (4)` on the first exit `(0,1,1)` from a centered vertex x;
* at least 7 at `(0,1,2)` up to permutation;
* `>(9/4)p^((i+j−4)/2)` if `i+j≥4`.

In particular, no doubled Y word can pivot into an unweighted X launch, irrespective of its original height or whether its price suffices. For a doubled Y `R|u+v`, `uv|x²`, `4x=pR+1`, write `G=(u+v)/R`. Reciprocity gives `(uv/p)=(uv/R)=−1`: at each odd prime dividing uv use `R≡−1/p` there and `R≡3 (4)`; at 2 use `R≡−1/p (8)` if `2|x`. Thus `p∤G`. The shares proportional to `G,pu,pv` give the unit share at the integral denominator `px`. This single p-free integrality condition already contradicts the first-exit bound.

**Proof.** Use HSUPPLY §§7,10, (8) and (10) with third root 1. From any centered vertex the two centered pivots are reflections. The third gives the primitive vector `F k², p a q², p b r²` in the notation (1). In a reduced continuation the last pivot is the unit share, and every next pivot increases the larger of i,j (after the tie). The root at the unit share is the new root in (8) by the coprimalities there. Thus it is k at the first exit. At the second, pivoting `p a q²` gives the p-free root

    4 b J F r k − p q = q k + 4 b² J r³ ≥ 7,

by (1); the other choice is symmetric.

Put `L=16abJ²F`. As in HSUPPLY §10, `L≤32p²/9`: at the minimum `F≤(ab(qr)²+1)/3`, `ab≥2`, and `x≤2p/3`. With primitive numerators `A z², p^i B y², p^j C t²` at the indicated state, `A,B,C` are the fixed coefficients `a,b,F` permuted. By (8) their sum is `4ABCJ z y t`. This exceeds `2 p^((i+j)/2) √(BC) y t` by AM–GM on the last two summands. Squaring gives `L A z²>4p^(i+j)`. Since `A≤L/16`, the asserted lower bound on z follows. ∎

## 5. Classification even allowing a second copy of p

Identify reciprocal words; write `X₀,X₁,X₂` by the absolute exponent of p in the word. Count ordinary doubled vertices of §1, **with no label cutoff**, occurring on one full pivot orbit, permutations allowed. These are counts of vertices, not of all rational triples in the orbit. To get the triple of a vertex use the splitting formulas of §1 whether or not integral.

**Theorem.** Every orbit meeting this set has one of the following rows. In the first two, n denotes the number of the two centered unit-share root positions attaining 1 somewhere, as defined in the proof. In the last three let `s=u/gcd(u,x), t=v/gcd(v,x)` on the unique Y.

| condition | X₀ | X₁ | S | Y | X₂ | total | orbit pays iff |
|---|---:|---:|---:|---:|---:|---:|---|
| some X₀; `n=0,1,2` | ∞ | `2n` | `2n` | 0 | 0 | ∞ | `n=2` (II) |
| no X₀ or Y; `n=1,2` | 0 | `2n` | `2n` | 0 | 0 | 4 or 8 | never |
| `s,t>1` | 0 | 0 | 0 | 1 | 2 | 3 | never |
| exactly one of `s,t` equals 1 | 0 | 2 | 2 | 1 | 2 | 7 | never |
| `s=t=1` | 0 | 4 | 4 | 1 | 2 | 11 | always (I) |

**Chart check.** At Y write `u=A s², v=B t², x=ABJst`. As in RAW §14, an exponent `a≤2b` of u at a prime of exponent b in x leaves root exponent `max(0,a−b)≤a/2`; hence `(As,Bt)=(st,J)=1`. Also `p∤uvxG` by §4, and G is prime to uv. For the other faces:

* At X one necessarily has `p∤x`: otherwise `p|R`, so `p∤uv` by the sum and coprimality, making it an unweighted launch, impossible by HSUPPLY §1. Orient any p letter into the second term. If the exponent is `e=1,2`, the shares are proportional to `U,p^e V,p G′` where `U+p^e V=R G′`, `p∤UVG′`, `(U,V)=1`, `UV|x²`. These are primitive and the root in the `pG′` slot is 1 (the denominator-variable there is x). The exponent-zero case is (1).
* At S every prime of x has positive Jacobi symbol at `4x−1` by reciprocity, including 2 when present. Since `uv` must have negative symbol, p must occur to exponent one and `p∤xR`. The analogous shares are `U,pV,G′`, and a zero-valuation slot has root 1 (denominator-variable `px`).

**The X₁ centering check.** In HSUPPLY §10 the unit pivot on X₁ could formally reject if `p|V+G′`. In fact, with `χ=(·/p)`,

    χ(UV) = (UV/R) = (−p/R) = −χ(x),       χ(VG′)=χ(UV/x)=−1.

For the first equality use `UV|x²` and reciprocity as in §1 of HSUPPLY. For the last use `G′≡U/(4x) (p)`. Thus `p∤V+G′`. The unit pivot gives a center: writing `U=A s², V=B t², x=ABJst` as at Y, it gives `V,G′,p A z²` with `z=(V+G′)/(A s)=(4B J G′ t−s)/p` integral and p-free. The two expressions give integrality by coprimality. On X₂ the same calculation with `pV` replacing V in the numerator of z gives `G′,pV,p A z²` with z again integral and p-free. This is Y: `x_Y=ABJzt`, `p(V+A z²)+G′=4x_Y G′`, `(Az,Bt)=1` by the second expression. From Y the unit pivot gives a center `u,v,p G R²` since `p∤R` by §4. In all these calculations the primitive shares satisfy HSUPPLY (8) by the displayed factorizations; centering does not change the p-free coefficient labels. For instance at X the total is `4xG′`, `G′` is prime to `UV`, and `UV|x²`, so HSUPPLY §10 step 1 holds and the p-free factors are exactly `A s²,B t²,G′`. The S and Y totals are similarly `4xG′,4xG`.

**Counting.** Hence every orbit under consideration has a center. Use HSUPPLY (10), denoting its three entries and their sum by

    a q², b r², p F z²,          T=4abJF q r z.

The centers form one walk by the two reflections `q↦4b J F z r−q`, `r↦4a J F z q−r`. Every point off this walk is reached by the third pivot, giving `p a q²,p b r²,F d²` with `d=4abJ q r−p z=(a q²+b r²)/(F z)>0`, then possibly a reduced continuation as in §4; the first exit has valuations `1,1,0` and the next step `0,1,2` up to order. The chart checks above locate all candidates:

* A center is X₀ iff `z=1`, in which case every center is X₀ by (1). The walk is infinite: once one increases one root to more than twice the other, alternating the two reflections increases strictly forever. This can start by reflecting the smaller.
* A mark `q=1` gives one S at the center (`x=b F J r z`, residual ratio `b r²/(p F z²)`) and one X₁ at its first exit (`x=b F J r d`, residual ratio `F d²/(p b r²)`). These substitutions satisfy both doubled budgets and the congruences directly, with sum quotient a. Likewise for `r=1`. Conversely every S or X₁ needs exactly such a mark by the root-1 condition in its valuation-zero or valuation-one position, respectively.
* A first exit gives Y iff `d=1`, with `x=abJ q r`, `R=z`, ratio `a q²/(b r²)`. Every X₂ needs the preceding exit to be Y by the X₂ calculation above. There are no further possibilities, since the largest valuation increases thereafter.

There is no permutation ambiguity in counting the marks: `χ(ab)=−1` at X₀ by §1 of HSUPPLY, at a Y center by §4, and when supplied by S by `χ(U G′)=χ(U²/R)=−1`, the last equality using `(p/R)=−1` at S. The X₁ centering calculation gives the same sign directly by `χ(VG′)=−1`. Hence `a≠b`. The primitive vector determines the labels and roots by HSUPPLY §10 and distinguishes the positions. Each vertex determines its triple and its marked first denominator; if both positions are marked their denominators differ. At a first exit the predecessor center is unique, by pivoting on the unit share.

For `q=1`, reflection of r produces a distinct second mark in the same position: a tie would give `r=2aJF z`, which by `(r,aJF z)=1` forces `a=J=F=z=1,r=2`, hence `p=4b−1`, impossible. Reflections leaving this edge increase strictly: the new q is `4b JF z r−1>2r` and subsequent changed roots keep exceeding twice the other. Thus there are exactly two marks in that position. The same applies to `r=1`; for both positions to occur, a center with `q=r=1` is necessary and sufficient. This proves the `2n` counts.

At a Y center `z=R`, `q=s,r=t`, `a=A,b=B,F=G`. Both reflections increase strictly here, since `4x G R>2 max(u,v)`. Each changed root then exceeds twice the other, so the product attains its minimum only here. Thus `d=1` only here, and all positions ever attaining 1 do so here. As `R≡3 (4)`, this precludes X₀. Payment at a center requires all roots 1, and at its exit `q=r=d=1`, also sufficient by HSUPPLY (8); beyond them some share valuation is at least two. This gives the last column.

Finally pivot on `pu` at Y. With

    s* = 4B J G t−p s = (p v+G)/(A s),      x* = ABJ s* t,

we get `A(s*)²,p²v,pG`, a vertex on X at `4x*−p` since `A(s*)²+p²v=G(4x*−p)`. Indeed `p∤s*`, `(s*,Bt)=1`, and `A(s*)²v|(x*)²`. The other neighbor interchanges the roles. Their ratios `x*/x=(p v+G)/u` and `(p u+G)/v` differ since `u≠v`. These are exactly the two X₂ vertices by the inverse pivot. ∎

## 6. Interleaving edits and pivots

Between edits of §2 through ordinary doubled vertices, allow any pivots, with no restriction on intermediate rational triples. Measure edits at the designated residual ratios, not unmarked pairs of slots at arbitrary intermediates. For both types of supply in §3 the first edit leaving the pivot orbit requires `h≥x^(1/3−o(1))` as grade grows, uniformly in p and l. In applying §5 the constructed roots are exact: `(st,J)=1` follows inductively by reducing the updates modulo primes of J, using `p∤J` and `4J=K`.

**Y.** On any Y with `s,t>1`, by §5 the only possible first departures are from the three vertices in its row. In the two X₂ neighbors `Z=GJ√(AB)` is unchanged and `x*/x>p³/(16 Z²)` by `p(u+v)<4 Z √(uv)`. Apply (2) at the vertex immediately before the departure, obtaining

    h ≥ (x/max(9p⁴ Z³, 144p Z⁵))^(1/3).                            (5)

At `b=2` in §3 both roots exceed one. The denominator in (5) is at most `144p^(5i+11)` by `Z≤p^(i+2)`, whereas (4) gives `log_p x≥2(i−2)⌈(i−1)/4⌉`, proving the claim.

**Weighted X,S.** In §3 at `b=1` use `(A,B,s,t)` after the final update. The S center has `a=A,b=1,F=B,q=s,r=1,z=t` in §5. Its exit has `d=4A J s−p t`, equal to the s *before* that update, hence greater than one. The center is the strict minimum since `t>s>1`: changing s gives `4B J t−s>2t`, changing 1 gives `4AB J t s−1>2s`. All later changes increase the product. Therefore no Y appears, and `n=1`. The four ordinary vertices are S and X₁ here and at the center with `s′=4B J t−s`. Their Z values are all `J√(AB)` (the marked coefficient 1 gives quotient 1), and the smallest x is `ABJ s d`, the X₁ of §3 before the final update (`t>d`). Write `x_min=ABJsd` and `x_S=ABJst`. Update `i−1` is even and uses coefficient `B=1` before the swap, so `s<Kd/p`. The final update uses `B=C` before its swap, giving `t=(CKs−d)/p`. Thus

    x_S/x_min = t/d < CK²/p² < p^(3i),

since `C<p^i` and `K≤p+p^i+1<p^(i+1)`. By (2) at any departure vertex and the §3 bound on Z,

    h³ ≥ x_min/(9p^(3i+10)) > x_S/(9p^(6i+10)).

By (4), `x_S>x_min≥p^((i−1)²)`, so the loss in either exponent of x tends to zero uniformly in p and l. ∎

## 7. Scope and screens

* **F1:** at a unit X or Y label with odd square input all p-free budget letters have positive Jacobi sign at the label by reciprocity, impossible for the desired −1. The source signs and the choice of l use nonsquareness. Not about scaled solutions.
* **F2:** no numerator-uniform supply of payment. Division by four enters the face equations; the separation proof alone is not a four-specific forcing input. The related weighted starts at `8/131,8/241` in HSUPPLY §8 are not evidence of payment.
* **F3–4:** no assertion of a launch at composite 4545, or of fixed-field or restricted-line supply at any prime, including 409, 2521 and 3361. For example (1) at 3361 allows `(a,b,J,F,q,r)=(5,34,5,1,1,1)` directly, without requiring the same representation elsewhere.

**Gap.** A pointwise supply of (1) without the threshold remains missing here. Even after supply a different orbit may be needed. Section 2 concerns *actual word ratios*, not congruences or a distance between their supports; e.g. changing the sign of a large exponent can be a large edit even on a single prime. It does not constrain a route that discards most of the ratio in one step. Only §6 permits arbitrary alternation, with the specified endpoints for edits. No inference from averaged counts, local representation, or a fixed menu is used.
