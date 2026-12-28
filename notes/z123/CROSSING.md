# CROSSING — opposite loans and the 0–0 obstruction

## §0

Result: Opposite loans across an all-A rectangle synchronize and descend except possibly when (2) holds (single edges: `s=t∈{0,1}`, explicit family (7) for `s=t=0`, `s=t=1` left open). The obstruction to synchronization really occurs at winding three, even allowing all retimings of both targets. For A edges across **arbitrary** switched rectangles, matching projected run counts of the suffix donors suffice for descent (§6), as do `D≤R` and `v>1` on both targets in the conflict orientation (§8). Residual case 1 is nonempty at the two-target slope level, not established on an actual P. For either letter there is a separate short donor test (§7).

Label: PROVED rel. [EISEN](../z114/EISEN.md) §§5,6,8,10, [MINWIND](../z115/MINWIND.md) §5, [SPLICE](../z120/SPLICE.md) §1 and [LOAN](../z122/LOAN.md) §§2,3,8,10; §7 also [COST](COST.md) §2 (5) at `6267c7cc4` for the supplied degree-two pairs; §5 finite checks CERTIFIED (Python integer engine and independent Opus replay, including geometric and synchronization checks).

Scope: Undeleted graph, prime `p≡1 (4)`. §§1–5 include all positions for the given rectangle, not arbitrary letters. Also applies to opposite single powers with the orientation and free-survival conditions below. §§6–7 require extra donor hypotheses. §8 limits failures of the retiming algorithm at arbitrary A edges; there is no proof of supply. Counterexamples concern synchronization of the supplied targets, not the descent conclusion, and are not minimum paths. No general Type I exit or ES claim.

Review: §§0–7 at `f48381591` (including `76dbd50e1`), cross-model [Opus 5.5](../../data/z123/xreview/REVIEW_CROSSING_OPUS.md) at `31ef868eb`, ACCEPT-WITH-FIXES, items 1–6 applied. Line-by-line reading, bounded arithmetic sweeps in §§3–4, independent matrix, genuine-cell and synchronization replay of §5; §§6–7 by hand, no switched-rectangle replay, §6 ideal witnesses checked only for plausibility. Upstream inputs and priority not re-audited.

Review R2: diff `f48381591..73d5a7623` (§0 edits, §7 sentence and §8), cross-model [Opus](../../data/z123/xreview/REVIEW_CROSSING_OPUSC.md) at `7113394aa`, ACCEPT-WITH-FIXES, required items D.1–4 applied; D.5 requested no change. §8 by hand, bounded exact single-target arithmetic replay, sampled slope and rectangle checks through length six, two-target slope matches and §5 script replay. §§2–3,6 used as interfaces, §7 not reproved. No check that the R2 two-target matches occur on an actual P.

Triage: METHOD-CX / scoped descent

STATUS delta: none

|Screen|Test|
|---|---|
|F1 odd squares|The starting odd path needs a negative character by EISEN (5), not available at an odd square.|
|F2 numerator eight|The two width-two shears give four; no even multiplier is forced. No inference at 241; 131 outside the prime class.|
|F3 composite zeros|Uses the private/common slit graph at prime level (the two boundary trees of EISEN §8, in particular the two cusp types). No shortening from winding three alone, as at 4545.|
|F4 restricted|The degree-one output can be any full Type II, not ★ or `II₁`. The synchronization miss at 3361 is at an `II₁` zero, not a Type II zero.|

**Screen.** This is a fixed-p construction. No fixed-family, sign-to-class, average, pigeonhole or relaxation-to-ES step is used. It takes actual paths, not just projected labels, as input. The output when successful uses EISEN (7) for its divisor class; neither the supply of the paths nor an exit from the residual family is inferred from signs. These are potential B2 issues, not solved by the descent.

## 1. Statement

Use normalized tapes `F,G` with `H F=G H`, where

    A=[[1,0],[2,1]],   B=[[1,−2],[0,1]],   H=[[0,1],[p,0]].

Use the actual directed based graph of EISEN §8; O is its base. A positive O-return has winding one iff it gives Type II. Let P be any positive O-return of **odd** winding `r>1`. Supply two signed O-walks of winding one each, of the form `U I⁻¹ V` with U,V directed and I a nonempty stretch of one tape of an actual retiming of P. They may use different retimings. The negative letters of I must survive free reduction. For **one edge** this is no restriction: otherwise the reduced pair is already positive of winding one.

Take I on f for one target and on g for the other. If they can be used in sequence, apply §2. Otherwise, after possible simultaneous reflection with traversal reversed, use the following configuration in P's prefix grid (coordinates count letters):

    f: (a,b) → (a+l,b),           g: (c,d₀) → (c,d₀+j),
    c≤a,  b≤d₀,      f[c,a+l) and g[b,d₀+j) consist entirely of A.     (1)

Here `[i,k)` denotes the moves between counts i and k, and `l,j≥1`. For two single edges the orientation is automatic in a conflict, not the all-A condition. For longer blocks it is an actual restriction on their offsets. Reversal interchanges the roles of the arms; we always refer to the displayed orientation.

**Theorem.** Under (1) the two supplied targets can be jointly used, allowing retiming and moving a negative power across letters of the other tape, **or** all of the following hold:

* Place each loan as far as possible along the other tape in the rectangle by moving it across the initial A's of V on that tape, up to and including passage beyond the opposite block if possible. Write `s,t` for the residual distances in f and g, respectively, from the shifted positions to the **last** f and g exit tails `a+l−1,d₀+j−1`. Both are nonnegative. At both stalled positions the positive tape of the target is at its **first turn**, not inside either street.
* With the positive tape listed first, the g-loan target and f-loan target respectively have the forms

      (u,v,w), (S,n,−j,h,Z);        (u′,v′,w′), (T,n′,−l,h′,Z′),

  lists of exponents starting with A; all unnamed signs are positive. Set

      R=4nS−1,  q=4hZ−1,  D=(hZ−nS)/v,   W=4wZ−p,

  and similarly with primes, using T in place of S. Then

      R=R′,     D=(s+1)R+T,    D′=(t+1)R+S,                         (2)
      W+4(j−1)D+4s(R+S) = W′+4(l−1)D′+4t(R+T).

  In particular `D,D′>R` and `p≡4ST mod R`, with the **positive** sign.
* For `l=j=1`, **either `s=t=0` or `s=t=1`**. For `s=t=0`, one gets the explicit common-tail family of §5, allowing separate suffixes for the two targets. The branch `s=t=1` remains open; it is not asserted empty.

Whenever synchronization works there is a strictly cheaper odd directed O-return; at `r=3` this is Type II. Thus e.g. for two single edges in (1), **if either target has already read a B on its positive tape at the supplied position**, this gives descent, with no `W>2D` or approach-ratio test. In the case where (2) holds there is no assertion that a different synchronization is impossible. The same theorem applies to a minimum odd P if the hypotheses can be supplied. Existence at such a minimum is not assumed.

## 2. Retiming and descent

Use the open-cell rule of LOAN §2: ordered feasible cuts of the same words can be realized together by generic geodesic segments; two incomparable cuts give the entire intervening rectangle. In (1) the endpoints `(a+l,b),(c,d₀+j)` supply that rectangle. Hence the shifts in the statement are genuine. For example, to move the g loan right by one, the initial A on the f suffix of its signed target can instead be taken before the negative block, going across the top and then down the shifted column. This uses exactly the same lifts as the old block, extended over the rectangle, with no common slits. If the f A is not yet first in the interleaving of V, the cell just across it is available both on the rectangle and on the positive suffix by the ordered-visit rule: its two projected positions are prefixes there. Use the same argument independently for f. If g passes beyond f, use the shifted g position and the **original** f position, and conversely. This is why the offset hypotheses in (1) matter for blocks.

For synchronization write `P=P₀ I₁ P₁ I₂ P₂`, `T_i=U_i I_i⁻¹ V_i` in that order. The three returns

    P₀ V₁,      U₁ P₁ V₂,      U₂ P₂

are directed and nonempty: the negative power on each target is flanked on its own tape by positive powers (LOAN §3). They have total winding `r+2` by the winding cochain. If just one is odd, the two even ones cost at least four combined; if all three are odd, the smallest costs at most `(r+2)/3`. This is LOAN §10's argument; no global minimality, cheaper-even supply or symmetry is invoked.

## 3. Two crossed exits after a failed shift

Assume both shifts stall. Consider first the g loan and use f as the first tape. By LOAN §3 the surviving negative A has to be in the middle of the five-run tape, giving the form in §1. The other tape must have next letter B after the block. Indeed A would allow another shift. If the other tape had ended, its relative matrix at the forward g tail would be `B^h A^Z H` by the remaining path to O. Its real inverse image of 0 is negative, and its image of 1 is negative, inconsistent with the two possibilities for a crossing below. So the f position is `A^u B^i` with `0≤i<v`.

Matrix multiplication, or LOAN §3 (4) with negative exponent `−j`, gives, writing `E=4uS−p`,

    D=pn−Ru=qw−ph,      q−R=4vD,           E=W+4jD,
    u=nE+D,             w=hW−D,           vW=jR+S+Z.                 (3)

Indeed `v p=RZ+qS+jRq`, `v w=−jh+(n+h+4njh)S`; substitute for W, and reverse for E. Both W and E are positive: `vW=jR+S+Z` and, on reversal, `vE=jq+S+Z`. The relative matrix `G_prefix⁻¹ H F_prefix` at the shifted g **tail** (after the negative power in the target) and at the tail of its **last** forward step are respectively

    N=[[2D,−k],[−W,−2m]],        N*=A^(1−j) N,
    k=R+4iD>0,     m=(v−i)W−Z=S+jR−iW.                               (4)

This follows from `(A^S B^n A^(−j))⁻¹ H A^u B^i`; k lies between R and q. The matrix N* has `W*=W+4(j−1)D` and `m*=m−(j−1)k=S+R−iW*` in the same positions. Treat f symmetrically, exchanging the charts.

Every f exit crosses every g exit in the rectangle, since the four open cells on their four sides are available. In the current charts the exits have boundary intervals `(0,1)`. For a crossing with relative matrix M there are just two cases (LOAN §8):

* **0–0:** both `M(0), M⁻¹(0)` are in `(0,1)`;
* **1–1:** both `M(1), M⁻¹(1)` are in `(0,1)`.

Indeed the real map reverses circle orientation. In (1) **all these crossings have the same case**: consecutive A exits share the same 0 cusp, on each tape. This also justifies the use of the crossing test before (3).

**Exclude 1–1.** Put `B₀=k−2m`, `B*=k−2m*`, `A*=W*+2D`. The inverse images of 1 using N and N* give

    0<B₀,    0<B*=B₀+2(j−1)k=2i A*−R−2S<A*.

Indeed if `D≥0` both `W+2D,A*` are positive since `W>0`, and if `D<0` then `W>−4jD` by `E>0` and (3), again giving both signs. In particular `i≥1` and

    B* < (R+2S)/(2i−1).                                               (5)

We claim **`B*<k−2D`**. If `i≥2`, use `4S≤R+1` and

    k−2D = R+(4i−2)D ≥ min(R, (3R+(2i−1)q)/(2(i+1)))

by `v≥i+1` and (3). Both alternatives are at least `(3R+1)/(2(2i−1))`, proving the claim by (5).

Suppose `i=1`. For `D≥0` one must have `j=1`, since otherwise `B*>2k≥2R>R+2S`. For `D<0` one has `k≥(R+q)/2`, so `j≥3` is likewise impossible, and `j=2` requires `q<2S`. In that last case

    W*=(R+q+S+Z)/v<R+S

because `v≥2, Z≤(q+1)/4, q+Z<R+S`. For `j=1, D<0` the same bound follows from `Z≤hZ<nS<R+S`. Thus in either negative-D case `m*=R+S−W*>0>D`, which proves the claim. Finally let `j=1, D≥0`. Failure of the claim gives `m*=R+S−W≤D`. But `A*=W+2D<R+2S` gives `D<S`, hence `W>R`. Then `Z=vW−R−S>(v−1)R−S`, so

    vD=hZ−nS ≥ (v−1)R+1−(n+1)S ≥ vS,

using `R=4nS−1`, `v≥2`, contradiction.

Transport to the pair of last exits. From N* this takes `s` right A steps, yielding `C=N* A^s`; from the other loan it gives `p C⁻¹=(N′)* A^t`. In `N* A^s`, the absolute difference of entries in the second column is `B*`, while the absolute sum of entries in the first row is `k−2D+2s k`, strictly larger by the claim. But under `C→p C⁻¹` these two quantities exchange. This excludes 1–1 for the pair.

## 4. The surviving arithmetic

In 0–0 the inverse image of 0 under N requires `2D>k=R+4iD`, forcing `i=0`. Thus at the last pair of exits

    C = [[2(D−sR),−R],[−W−4(j−1)D−4s(R+S),−2(R+S)]].

Comparing `p C⁻¹` with the other loan proves (2). The congruence follows from the determinant. This argument uses the actual signed targets; an arbitrary crossing of two A streets does not give (2).

For single steps let `c₀=(R+1)/4` so `S,T≤c₀`. From (3), `Z≤hZ=c₀+vD`, hence

    W ≤ D+R+S+c₀,          W′ ≤ D′+R+T+c₀.                           (6)

If `s=0<t`, (2) would give `W>4t(R+T)` while (6) gives `W≤2R+T+S+c₀<4(R+T)`. Similarly when `t=0<s`. Suppose `s,t≥1`. At the original lower-left of the **remaining** rectangle (the two shifted coordinates) the matrix is `A^t N`, with columns `(2D,4tD−W)` and `(−R,−2D′)`. Its image of 1 must be outside `(0,1)`; more precisely

    W−4tD+2D+2D′−R>0.

Indeed the top entry at 1 is `2D−R>0`; if the bottom entry were at least this, the exit would not be 0–0 (equality would share a boundary point). With (6) this gives `(4t−3)D<2D′+S+c₀`. At `t≥2` the left side exceeds `(8t−6)R` while the right is at most `(2t+2)R+4c₀`, impossible since `4c₀=R+1`. Hence `t=1`, and symmetrically `s=1`.

## 5. The common tail can be real

Take `R=4c₀−1, S,T|c₀, D=R+T, D′=R+S`. Suppose positive `W,v,h,w,Z` satisfy

    p=RW+4DD′,     vW=D′+Z,      hW=D+w,       hZ=c₀+vD.             (7)

Still require p prime `1 mod 4`. At `N=[[2D,−R],[−W,−2D′]]` the 0–0 crossing holds since `R/(2D), R/(2D′)` lie strictly inside `(0,1)`. The following words provide both targets:

    U_g : (u)          (S,c₀/S)       u=(c₀/S)(W+4D)+D,
    U_f : (T,c₀/T)     (u′)           u′=(c₀/T)(W+4D′)+D′,
    V   : B^v A^w      B^h A^Z.

Direct multiplication gives `U_g: O→A⁻¹N`, `U_f: O→NA`, `V:N→O`. For instance `w v=c₀+hD′` follows by eliminating Z. The four corner cells at N are genuine: N is a relative matrix by the first prefix identity, and in the two charts the crossing gives all four open cells. Therefore the indicated legs are actual by joining generic interior points: the two tree itineraries are precisely the prescribed positive words. Take the inverse g or f edge after `U_g` or `U_f` respectively and follow V. These targets have winding one by LOAN §3's sign formula (or directly six positive runs and one additional positive and negative run in total, subtract two exterior signs). They are constructed without an initial winding-one directed return. Conversely (2) with `s=t=0, j=l=1` supplies (7) from the g loan alone; the f loan could initially have used another suffix.

**Two finite examples.** Here are P's of the form `J (A×A) L`, with J ending at N and L starting at `A⁻¹ N A`. Lists start A. At the indicated square take g first for the g loan and f first for the f loan.

|p|`(R,S,T,W,v,h,Z,w)`|J tapes|L tapes|winding|
|---|---|---|---|---|
|1801|`(15,1,4,39,1,1,23,20)`|`(1,42,1,1,1); (453,8)`|`(1,5,26,5,1); (3,56,474)`|3|
|3361|`(23,3,6,15,2,16,4,211)`|`(1,422,20,1,1); (841,1,33,5,1,1)`|`(3,68,1146); (1,1,2,2,1,9,4,1,1)`|5|

The equations of J and L at these open cells give legal paths by the same argument. The two targets cannot be synchronized **even allowing any retiming of P and any retiming of their signed words**. The complete lists of candidate positions `(other-tape prefix length on P, loan-tape prefix length on P, other-tape prefix length on the target)` are

    1801   g: (45,461,478), (46,461,479)     f: (461,46,119)
    3361   g: (444,882,290), (445,882,291)   f: (882,445,145).

These are supersets: require an A at the specified position and equality of the exact relative matrices at the forward tail, not even overlap. Neither order works. Replay [scripts/z123_crossing.py](../../scripts/z123_crossing.py):

    ulimit -v 900000; timeout 60 uv run --offline --no-project python scripts/z123_crossing.py

It checks (7), primality by trial division, the path matrices, and the total turns of P and each of the three donors `J V`, `U_g (f-A) L`, `U_f (g-A) L`. These donors cost two each at 1801 and three each at 3361. Finally it enumerates all projected prefix pairs as described (no Cartesian-product storage). For path realization this script checks only matrix identities, not open overlaps; the proof uses the generic-geodesic argument. The Opus review independently found monotone paths through genuine cells for all the stated legs and returns, and independently replayed the non-synchronization lists at both primes. In particular this is a genuine conflict of two complementary donor pairs at winding three, with the same prefix donor on both sides. It does **not** refute a claim about a minimum odd path: both primes already have solutions, for instance Type I with `(e,a,b,D)=(15,1,614,11)` and `(11,9,13,79)` respectively in `4abD=pe+1, e|a+b`.

**Gap.** I have not proved an arithmetic exit from (7), let alone forced (1) at a prescribed prime. The positive sign `p≡4ST mod R` is the wrong sign for the usual static Type II contact on `c₀`, and no sign-to-class replacement is justified. Extending the proof past this point requires changing the supplied targets, using a different corner or paying the prime arithmetically. It is not enough just to allow more interleavings.

## 6. Exclude all switches with matched suffix donors

Here the rectangle may contain arbitrary words. Keep **only the two loan letters A**: they can be located anywhere on P. In the case of conflict take the orientation `c≤a, b≤d₀` as in (1), with `l=j=1`. For the g target `U_g I_g⁻¹ V_g`, the **suffix donor** `D_g` is `U_g` followed by the portion of P after the g loan, using its own retiming. Define `D_f` likewise. These are intrinsic pairs of tape words; shifting either loan across letters of the other tape does not change its donor. If reversing the configuration, use the suffix donors in that orientation (the reversals of the former prefix donors).

**Theorem.** Assume `D_g,D_f` have the same number of B-runs on f, and likewise on g. Then the two targets give Type II or a strictly cheaper odd return. In particular this applies if both suffix donors are balanced (equal B-run counts on their two tapes) and of equal winding. For winding-three P, balance alone suffices: for each loan the two donors have total winding four, and unless one pays, both cost two. No arithmetic condition on the turns or lengths of either target.

**Coordinates on the exits.** Work after the maximal independent shifts of §2, here across arbitrary matching letters. Suppose both stall; a freely cancelled loan already gives Type II. Write X for P's f word **from the shifted g position up to and including the last f exit**, and Y analogously on g. The last letters of both X,Y are A. Let `L=(L_f,L_g)` be P's suffix after the last square. In particular

    D_g = (U_g(f) X L_f, U_g(g) L_g),     D_f = (U_f(f) L_f, U_f(g) Y L_g).     (8)

Here the U's are at the shifted positions. The two words `U_g(g),U_f(f)` have two runs each, ending in B. Both pieces of L are nonempty: otherwise one of the donors would end in B. The positive f tape of the g target has three runs, and the shifted position is interior to it. Indeed if it had ended we would be at a projected O tile in f, so the first f exit in X would have to be A (the B exit is common). This is impossible by §3's test with `B^h A^Z H`. If the f prefix were empty, again only A could come next on P there, agreeing with the first letter of the target and contradicting failure of the shift. Similarly on g.

For **any** of the crossed pairs normalize each exit to A by the rotation `S₀:z↦−1/z` for a B exit. This preserves orientation, swaps the letters, and preserves the quadrangle. Use slope `x=z/(1−z)` after this rotation, i.e. columns in the frame with vectors `(0,1),(1,1)`. In (9)–(10) matrices act on columns `(1,x)ᵀ`, slope **second coordinate divided by first**. Thus R in (9) acts by `x↦x/(2x+1)` and S by `x↦x+1`. The exit is `x>0` and the opposite directed exit is `−1<x<−1/2` (B in this frame). The entrances are `−1/2<x<0` for A and `x<−1` for B. Chart changes between successive **exits on the same tape**, from later slopes to earlier slopes, are

    R=[[1,2],[0,1]] for repetition,     S=[[1,0],[1,1]] for a switch.   (9)

These follow by writing A and `A S₀`, respectively, in the stated frame, up to overall sign. At a crossing the relative matrix in these frames, f to g, has one of the forms

    0:  [[a,b],[c,−d]],           1:  [[−a,b],[c,d]],                (10)

with all four parameters positive, taking either overall sign; the letters here are local and unrelated to (1). Indeed `y=(c−dx)/(a+bx)` or `(c+dx)/(−a+bx)`: the orientation-reversing map has respectively the two zero endpoints or the two infinite endpoints inside the opposite exits. Interchanging f and g exchanges a,d and leaves b,c unchanged.

Move along f through X while holding the final g exit fixed; every such pair crosses. Right multiplication by (9) preserves the case in (10). In case 0, R requires `d>2c` and sends `(b,d)→(b+2a,d−2c)`; S requires `c>d` and sends `(a,c)→(a+b,c−d)`. In case 1, R requires `b>2a` and sends `(b,d)→(b−2a,d+2c)`; S requires `a>b` and sends `(a,c)→(a−b,c+d)`. These requirements follow from the crossing signs, not just determinant. Thus X and Y, each read towards the last pair on its own side, have the same case throughout.

**Start and end constraints at the first f exit in X.** The shifted g target's continuation after the inverse A starts in the opposite positive exit on each tape: on g by free survival, on f by failure of the shift. Its terminal O lift thus gives boundary witnesses `x=−u, y=−v`, `1/2≤u,v≤1`. For precision, the two cusps of the omitted imaginary diagonal of the terminal O lift are common to its two tiles, so they give **two distinct** such witnesses in the closed intervals. The reduced tree words from the cut to the terminal cells ensure containment in the indicated closed half-planes. This gives

    case 0: b = c/(uv)+a/u+d/v > a+c+d,
    case 1: c = av+du+buv > (a+d)/2+b/4,                            (11)

where strictness uses the two witnesses.

Similarly the initial O lift supplies two witnesses `x=−r` in the closed f entrance of the preceding letter, and `1/2≤y≤1` in g. Indeed the g prefix ends in B on the far side of the A exit; the B entrance `[1,∞]` in that head's original real coordinate is carried by A to `[1/3,1/2]`, hence the stated slope range. Work with a finite r, always available. In case 0,

    y=(c+dr)/(a−br),

so `a>br`, giving `r<1` by (11). The preceding f letter is therefore the **same** as the first letter of X. Also `a>c` (use a positive r, since both witnesses are now in the finite A entrance). In case 1,

    y=(dr−c)/(a+br),

so `r>c/d>1/2`, forcing the preceding letter **different** from the first of X. Also `d>b/2`. The same conclusions apply with f and g exchanged on Y.

**Transport.** In case 0 the inequalities `a>c` and `b>c` survive (9) to the last square, so there `a,d>c` using both sides. Moreover **at most one of X,Y has a switch**. If X has one, at its first switch d must be less than the initial c on that side. The final d is no larger, but equals the final a on the Y side, strictly larger than that side's initial c. Thus the initial c of X strictly exceeds the initial c of Y. Both switches are impossible. In case 1 the inequality `d>b/2` survives, so finally `a,d>b/2`.

At that last square P goes through both A exits. On each side the first letter of L puts the terminal lift's common ideal witnesses at slopes in `[0,1/2]` if A or `[1,∞]` if B, by (9). In case 0 the points of the real boundary with both slopes nonnegative satisfy `0≤x≤c/d<1, 0≤y≤c/a<1`, and in case 1 they satisfy `x≥a/b>1/2, y≥d/b>1/2` (allow infinity). The common ideal witnesses therefore force both pieces of L to begin A in case 0 and B in case 1.

**Count the runs in (8).** In case 0 suppose X has no switch. Then X is entirely A. The f prefix `U_g(f)` ends A and its remaining positive tape starts B, hence the prefix is a single A power. It and X merge with the initial A's of `L_f`. But `U_f(f)` has two runs and ends B, giving the other f tape two runs more, a contradiction. The argument for Y is symmetric. In case 1 the joins `U_g(f)` to X and X to `L_f` are both switches; `U_f(f)` on the other hand ends B and merges with `L_f`. Thus `D_g` has at least one more f run than `D_f`. In each case the run counts contradict the hypothesis, since both positive donor tapes start and end A. This proves the theorem.

## 7. A donor test for either letter, including powers

This test is separate and simpler. Drop all letter restrictions on the rectangle, and allow either A or B, independently, for the two loaned edges. More generally the two loans may be arbitrary freely surviving **single runs** in the offset orientation `(c≤a,b≤d₀)` of (1). As before only consider this orientation after testing direct ordering, and use the suffix donors in the selected orientation. Assume each suffix donor has at least five runs on each tape and on each tape the following property holds for the pair:

> Equal final A exponents imply that one word is a suffix of the other.

Then no proper conflict exists in this orientation, so the loans are directly ordered and §2's descent applies for odd `r>1`. To see this suppose (1)'s proper conflict. Formula (8) holds without shifts, with X,Y ending in the respective forward loan blocks. The last g letter of Y and the last of `U_g(g)` are different by free survival. By LOAN §3 there are at most three runs of `U_g(g)` before the reversal (interior negative run of a three- or five-run word). Thus `L_g` contains at least two runs since `D_g` has at least five. In particular the last A exponent is identical on both g donors. But (8) says they disagree immediately before this common suffix, impossible for nested words. For a one-edge loan that does not survive we have Type II instead. The proof actually needs only the indicated one-tape condition, and the ordering contradiction extends to a multi-run g-only block if the number of g runs before its freely surviving reversal is between one and three.

**Application.** Let `p=16d−7` prime, `d≥2`, and take the independent donor from COST (5):

    (d,1,1,1,6d−2),          (4,d,1,1,1).

Allow the two suffix donors to be any positive powers, independently, of either tape ordering, with or without reversal. Their final exponents `6d−2,1,d,4` distinguish the four possible generating tapes (`d=4` gives 57, not prime). Concatenating copies does not alter the final exponent. Hence the hypothesis holds. At a global odd minimum `r>1`, this excludes opposite freely surviving single-run loans in the specified orientation whose two suffix donors are both powers of tape orderings or reversals of the COST (5) donor, and likewise in the reverse orientation if the prefix donors also belong to the family. For multi-edge loans this does not exclude other offsets. It does **not** shorten an arbitrary odd P from a donor alone: COST §2's actual `D P⁻¹ C` loan need not use one tape, let alone one edge. The distinction between constructing a donor and supplying the two narrow loans remains essential.

## 8. Arbitrary A edges without matching donor counts

Use §6's setup **without** its hypothesis on `D_g,D_f`: the two single loan letters are A, with arbitrary positive letters in between on P. Still use the orientation in (1). For each surviving target take `u,v,w,S,n,h,Z,R,q,D,W` as in §1 (with `j=1`, and the positive tape always listed first). The signs of D on the **two** targets are not independently reoriented.

**Theorem.** If the shifts of §6 both stall, one of the following must occur:

* Case 0 of (10). On at least one side, say g, X has no switch, and the shifted position is at `A^u` on the positive tape. With `s=|X|−1`, **`D>(s+1)R`**.
* Case 1. **`X=Y=BA`**. Both shifted positions are immediately after the first A of the last A-run of the positive tapes. On at least one side, say g,

      v=1,               Z+2D<S≤2Z+3D.                               (12)

In particular `D≤R` and `v>1` on both targets suffice for synchronization and descent at **every** such placement. There is no `W>2D`, approach-ratio or middle-street hypothesis.

**Non-vacuity at the slope level only.** The [R2 review §C.4](../../data/z123/xreview/REVIEW_CROSSING_OPUSC.md) found same-prime pairs of closed signed target words realizing the case-1 equations and crossed slope data. For example, at `p=5861` both targets in their own tape order have `(S,n,v,h,Z,D)=(4,5,1,2,8,−4)`, with `(a,b,c,d)=(71,4,205,71)` at the last square and `δ=0`. They satisfy `D≤R` but not `v>1`. This is not a construction of an actual P carrying both loans; full witness and entrance conditions and realization on P remain unverified.

**Proof.** By §6, case 0 has an unswitched side and then the first-turn description. At its last crossing, the slope matrix (10) has `c=R` and `d=2(D−sR)−R` by (4) and the slope frame. The strict `a,d>c` at the last square in §6, obtained using both sides, proves the assertion.

In case 1 choose the g side so that **at the last square** `a≥d`, possible by exchange. Throughout X its a decreases weakly and d increases weakly, by (9). In particular `a≥d` at the initial crossing on this side. If the first letter of X were A, the next letter on the positive tape of this target would be B, so the position would be `A^u B^i`, `0≤i<v`. The proof of (5) and the strict bound immediately below it use only this crossing when `j=1`. They give `a=B*<k−2D=d` in the slope matrix. Hence X starts B.

Use subscripts 0 for (10) at this first crossing. The position on the positive tape is inside an A-run by §6 (both preceding and following letters A). For clarity, before transforming to slopes, normalize the f-B exit by right multiplication by `S₀=[[0,−1],[1,0]]`. In those coordinates the relation with the slope parameters, choosing a sign, is

    [[d₀−c₀, c₀],[a₀+b₀+d₀−c₀, c₀−a₀]].                            (13)

The subscripts here are local, not the indices in (1) or §5's `c₀`. Here S in the exponent formulas denotes the initial A exponent of the signed tape, not the switch matrix S in (9).

In the first A-run with `κ≥1` letters still to go, the matrix is (4) at `i=0`, right multiplied by `A^(−κ) S₀`. With the sign giving positive upper right, this gives `c₀=2D+2κR≥3R/2` by (3), `d₀=c₀+R`, `a₀+b₀=R+2S`. Thus `a₀<d₀`. In the **last** A-run after `λ` letters, `1≤λ<w`, use (4) at the B-run end (its matrix identity holds there too), right multiplied by `A^λ S₀`. This gives

    c₀=2λq−2D,       d₀=c₀−q,       a₀=c₀−W+4λZ,
    b₀=W−(2λ−1)(q+2Z)+2D.                                          (14)

Here `D<q/(4v)` by (3). Since `a₀≥d₀`, `W≤q+4λZ`. With `b₀>0` this gives `(2λ−2)q<2(Z+D)≤q+1/2` as `Z≤(q+1)/4`. Therefore `λ=1`.

**The small middle power.** The bounds `q+2Z−2D<W≤q+4Z` and `vW=R+S+Z` imply

    R+2S>(2v−1)q+(4v−2)Z,     R+S≤vq+(4v−1)Z,
    S>(v−1)q−Z,                 5S≤vq+(4v−1)Z+1.

In the last inequality use `4S≤R+1`. Hence `(4v−5)q<(4v+4)Z+1≤(v+1)(q+1)+1`, impossible for `v≥3`, since `q≥3`. If `v=2` then `3q<12Z+1`, so `q=4Z−1`; this gives `S≥3Z` but `5S≤15Z−1`. Thus `v=1` and

    b₀=S−Z−2D>0,     a₀=q+2Z−b₀,     d₀=q−2D,    c₀=2q−2D.

In particular `4(Z+D)<q`: for negative D use `4Z≤q+1` and `D≤−1` by integrality (`D=hZ−nS` at `v=1`), otherwise `S>Z` gives `R>4Z` and `q=R+4D`. No repetition (9) is possible along X: even the first would increase d by at least `2c₀`, greater than `a₀−d₀=2(D+Z)−b₀`, contrary to final `a≥d`. Thus X alternates from B to A, with an odd number `σ≥1` of switches. At the final square write the entries of (10) without subscripts:

    a=q+2Z−(σ+1)b,    b=b₀,     c=c₀+σd,    d=q−2D,
    0≤δ=a−d=2(D+Z)−(σ+1)b.                                         (15)

In particular `b≤D+Z`, proving (12).

**The full rectangle forces a two-letter word on each side.** Traverse Y in reverse from the last pair of exits. One cannot undo a repetition there: on the Y side it would require `a>2c` whereas `c≥c₀>a`, using `4(D+Z)<q`. Undoing a switch reduces c by a on that side. One still cannot undo a repetition immediately after that, since `c−a≥c₀−δ≥2q−4D−2Z>q+2Z≥a`. Nor can one undo two successive switches: keeping the **first** f exit in X fixed instead, that would require `c₀>2a₀` by (9) applied twice in reverse on the other tape. But `2a₀−c₀=2(D+2Z−b)>0`. The rectangle is essential here. Thus Y is A or BA.

At the last square `c>2a` since `c≥3q−4D` and `a≤q+2Z`. If Y is just A, the opposite positive tape is in B at that crossing, and (4) gives `c=R′+4i′D′, a=c−2D′` with `i′≥1` since `0<B₀′=2i′(A*)′−R′−2S′` by §3 (`S′=T`). This implies `c<2a` if `D′>0` and `c≤a` otherwise. Thus Y is BA. Its first crossing has slope parameters `(d+b,b,c−a,a)` in its own order. Since `c−a>a`, it is not the first A-run case of (13), which has the last parameter strictly larger than the third. By (14) applied to Y,

    q′=c−2a,        d+2b=q′+2Z′,      a=(2λ′−1)q′−2D′.                (16)

One has `6a>5q′`. This is immediate if `D′≤0`. Otherwise `W′≥q′+2Z′−2D′+b` by (14). Substituting into `S′=v′W′−R′−Z′` gives `S′≥(v′−1)q′+(2v′−1)Z′+2v′D′+v′b`. Thus `4S′≤q′+1−4v′D′` implies `12v′D′<q′`, since `Z′,b≥1` more than absorb the added 1. This proves the inequality.

If `σ≥3`, use (15)–(16): `q′=σq−2(σ+1)D−4Z+2(σ+1)b` increases with σ since `q−2D+2b>0`, while a decreases. Evaluating at three and weakening gives `q′≥3q−8D−4Z+4b` and `a≤q+2Z−2b`. Consequently

    5q′−6a ≥ 9q−40D−32Z+32b ≥ (17q−10−56Z+136b)/3 > 0,

using `q+1=4nS+4D≥4Z+12D+4b` and `4Z≤q+1`. This contradiction proves `σ=1`. Finally `q′=q−2δ` by (15)–(16), so `2(Z′−Z)=δ`. Then `a=d+δ=q′+2Z′−2b+δ<2q′` by `4Z′≤q′+1`. Equation (16) with `D′<q′/4` forces `λ′=1` as well. ∎

**Residual question.** The common product `(h+1)Z=(h′+1)Z′` follows from `q′=q−2δ` and `2(Z′−Z)=δ`. It holds trivially for the symmetric `δ=0` target pairs in the R2 review and cannot by itself exclude case 1. Any arithmetic exit would need more than this identity, even with the two-target examples satisfying (3). This does not resolve case 0, even its two common-tail loans at (7). No claim that every p has an A-edge pair, a pair with the indicated cut arithmetic, or any of the donor matches above.
