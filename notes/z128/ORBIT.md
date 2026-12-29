# z128 ORBIT — one numerical path per two-color orbit

This note concerns ORDER's reflections, not the rational rescaling of [z123 ORBIT](../z123/ORBIT.md).

## §0

Result: The minimum shuffle profile classifies the directed members of two-color orbits; short replacements give cost two at **both** portals and force an odd-winding drop at deep 3's for primes in 𝔐 (the six Mordell classes mod 840) outside `1 mod 3360`, also at deep 7's on the four classes `2,4 mod 7` in 𝔐.

Label: PROVED rel. [ORDER](../z127/ORDER.md) §§4–5 (reflection group, reduction of any directed orbit to one leg up to exchange, geometric folds), [EISEN](../z114/EISEN.md) §§5,6,8,10,13 and [MINWIND](../z115/MINWIND.md) §1 (normalized portal dictionary, switch counts and geometry), [SWITCH](../z121/SWITCH.md) §§1–2 (private slits), [TILT](../z124/TILT.md) §§1,4, [MIN](../z126/MIN.md) §1 and [DIAMOND](../z126/DIAMOND.md) §§1–2 (continuant calculus, minimum shuffle and length). The extensions of the rectangle, closure, minimum shuffle and length results to E legs are proved here in §§1–2 and used for the E assertions of §§3–4. §3's `j_A` terminology and five-step implication use [TWO §1](../z127/TWO.md). §4's asymptotic orbit supply alone additionally uses [BANK §8](../z127/BANK.md), [CORE §1](../z126/CORE.md) (3) and [CONTROL §4](../z126/CONTROL.md), hence LEAST §§1–3 (Burgess, Mertens, Brun–Titchmarsh, Linnik), PNT and FREEFORM (14) including Bourgain–Gamburd; ineffective. The use of these inputs includes their prerequisites. The finite arithmetic at 68329 in §4 is CERTIFIED by direct integer checks (author's scratch Python and independent Opus C and D replays below); the congruence tables are identities by substitution. No priority claim.

Scope: One prime `p≡1 (4)`, at every positive cost ν. §2 classifies the **directed** members of the `W₂`-orbit of the terminal edge with the initial edge fixed, not arbitrary undirected edges. Within the orbit neither winding nor total letter length changes. The parity (2) of tape changes at odd depths decides which portal a numerical path with chosen instructions reaches. In the orbit an O-return is available iff the input ends at O or the profile has a free odd depth s (`d_{s−1}²≡p mod 2d_s`). The drops use replacements outside the orbit. §3 defines deep and confines the indicated labels on legs of the unrestricted least odd O cost r. The cost-two lifts are even; §4's compact supply need not be at the minimum. Not a proof that a shortcut must exist, not ES. No prime with `r>1` is known here.

Review: Cross-lab Opus, all **ACCEPT-WITH-FIXES**. The bounded replays below test the algebra, not the asymptotics or the case `r>1`.

* [A](../../data/z128/xreview/REVIEW_ORBIT_OPUS.md) `fb72baff5` on `45117117d`, §§0–2 by hand except the chart rotation in (4), checked numerically. Independent bounded Python: 18,522 matrix-enumerated legs at p≤37 (first tape through length 20, 19 at 37); 387 profiles/2,382 ordered pairs vs. ORDER reduction (L=4 through p=397, L=8 through p=37, L=12 at 5), 5,141 admissible lists without minimality required, 29,968 color-counted fixed cuts on 1,748 legs and 52,524 shuffles. No full `W₂` enumeration, upstream audit or single-fold replay above the stated `cd≤10⁶` cutoff. A's separate §4 objection does not apply: [ORDER §4](../z127/ORDER.md) explicitly requires **positive** l,m in (4), excluding l=0.
* [B](../../data/z128/xreview/REVIEW_ORBIT_OPUSB.md) `d44103d7b` on `45117117d`, §§1–2 by hand except the chart bookkeeping in (4), checked via outputs. Independent bounded Python replay (costs 1,2,3 through p=400,120,41 respectively): 37,700 legs including 18,636 E, 1,174 profiles vs. formal-fold BFS and price reduction, 277,196 moves, 602 ties; separate checks of (2) on 4,274 sequences, 624 K4 tests and the 512-member orbit at 1009. No boundary-row free-cut uniqueness replay or re-audit of ORDER's chamber theorem or upstream realization.
* [C](../../data/z128/xreview/REVIEW_ORBIT_OPUSC.md) `f666b5fb8` on `36f91b078`, §§0,3–4 by hand, table congruences, 68329 and independent matrix checks including (1)–(2), both portals at 488 primes below 200000, 301 small-label and 225 compact replacements, dyadic checks at 2,099 primes. Not a second audit of §2.
* [D](../../data/z128/xreview/REVIEW_ORBIT_OPUSD.md) `54186223d` on `36f91b078`, §§0,3–4 by hand using §§1–2, residue replays of the tables, 68329, dyadic `D=2^5,…,2^11` with seven odd cofactors each; capped cost-3/5 samples with 489,314 small-label and 771,153 compact replacements (label and bit checks, not E-concatenation matrices). C/D used the upstream supply statements without re-proving them.

A F1–5 (wave-qualified filename), B R1–5, C F1–8 and D R1–8 addressed here. No separate review of these edits or priority check.

Triage: NULL (structural; new congruence donor and sufficient shortening, not a smaller all-prime odd bound)

STATUS delta: none

| Screen | Here |
|---|---|
| F1 odd squares | Odd winding **returning to O** uses the negative sheet character. The §3 table identities can hold formally even at odd squares (e.g. 121 mod 840); they only give even donors or shorten a supplied leg, not odd supply. Realization here uses primality. |
| F2 numerator eight | The two shears have width two. Beyond row-specific hypotheses the cost-two programs use `p≡1 (8)` for divisibility of `p+7,p+15` by 8, not an even ET multiplier. No inference for 8/241; 131 is outside the prime class. |
| F3 composites | The level-p realization, private slits and two-portal orbit theorem are prime inputs. No formal drop `3→1` at 4545 ([MIN §4](../z126/MIN.md)). |
| F4 restricted | A one at O pays full Type II, not just ★ or symmetric `II₁` (misses including 409 and 3361 respectively). A one at E is K4, not the same target. |

## 1. Erase the tape names

Use normalized positive tapes F,G with `A=[1,0;2,1]`, `B=[1,−2;0,1]`, `H=[0,1;p,0]`, `H′=[0,p;1,0]`. A nonempty leg starts A on each tape; both end A with `HF=GH` (O), or both end B with `HF=GH′` (E). These are actual directed legs by the portal dictionary. Let n,m count switches on F,G; `L=n+m=4ν` where ν is the positive cost. Use the actual SL₂ words. All **digits** below are twice the powers. At i,j complete initial runs, `0≤i≤n,0≤j≤m`, write `d=D(i,j)` for TILT's label (their `E_ij`) and x,y,z for its previous neighbors on F, on G and on both. Recall

    d = K(F[:i]) K(G[:j]) − p K(F[1:i]) K(G[1:j]),
    xy−dz=p,    (d,x,y,z) starts at (1,0,0,−p),
    F digit t:   (d,x,y,z) → (td−x,d,ty−z,y),

with half-open slices, deleted-first continuant 0 on an empty prefix, negative continuants K, and exchange x,y for G.

**Rectangle extension to E.** TILT §1 treats O. Here are the details for an E leg, where n,m are odd. Digits are still positive even integers ≥2. The origin is 1, and `xy−dz=p` on every unit square by the two update rules, which preserve the initial determinant.

* Write `F=[a,b;c,d₀]`, `G=[a′,b′;c′,d′]`. Then `c=b′, d₀=p a′, p a=d′, b=c′`. On F the continuants omitting both ends, the first, the last, and neither are respectively `|a|,|b|,|c|,|d₀|`, with the two columns of F of opposite signs; similarly for G. Thus `D(n,m)=|cc′|−p|aa′|=|bc|−|ad₀|=1`. Extending by the last F digit gives `D(n+1,m)=|d₀c′|−p|ba′|=0`, likewise `D(n,m+1)=0`, and `D(n+1,m+1)=|d₀d′|−p|bb′|=−p`.
* Hence the corner neighbors x,y equal the last F,G digits. Reading the digits backwards starts at that corner with the original four initial values, so reverses the array by the same recurrences (exchange A,B names when reversing an E leg). On the two boundaries out of the origin the labels strictly increase by continuant growth; on the opposite boundaries they strictly decrease by reversal. These are DIAMOND §1's opposite signs for the boundary differences. In DIAMOND §2's action identity the final term `(x+y)/d` is exactly the sum of the two remaining digits, also for E.
* For nonempty prefixes the ratio of a continuant to its first-deleted continuant decreases as one appends digits, by the negative continued fraction. The product of these ratios at n,m exceeds p by positivity of the far corner, hence so does every earlier such product. This proves positivity throughout. Mod p the label is the product of the two full prefix continuants. Concatenate the E leg with its `U=W₄` image to get a directed O-return (ORDER §4); the two B runs at the seam merge on each tape, preserving all the switches of the first leg. If either prefix continuant vanished at a switch, the next slit would be common, impossible by SWITCH §§1–2 on this O-return. These are all the rectangle inputs needed for TILT §4, MIN §1 and DIAMOND §§1–2.

**Closure.** Conversely a sequence of positive-label steps reaching 1 after `L=4ν>0` steps completes by appending x,y. They are positive even by the recurrence, and the two indices have equal parity. The two updates at the end give the extended labels `0,0,−p` above. In TILT §1's rotated chart this is `[0,1;−p,0]`. Even/even indices before the two final digits give O as there. Odd/odd indices become even/even after appending, so undoing the chart rotation is right multiplication by `[0,1;−1,0]` projectively, giving `diag(1,p)` in original coordinates, i.e. `HF=GH′` up to sign. The upper-right entry mod 4 fixes the sign. Thus this too is an actual leg, by MINWIND §1's positive-word realization.

On an arbitrary shuffle (monotone path in i,j), forget the names of the steps. The admissible numerical paths are exactly positive lists `d₀,…,d_L` of units mod p with endpoints 1, alternating odd and even starting odd, satisfying the following local test. At each internal depth s write `(a,b,c)=(d_{s−1},d_s,d_{s+1})` and choose **either** allowed instruction:

    S :  2b | a+c;           M :  b | p+ac, and 2b | p+ac if b even.       (1)

S continues on the same tape as the preceding step; M changes tapes. The initial tape is free. To see sufficiency, suppose the last step was F. Then `x=a`, and `y` is determined mod `2b` by `a y ≡ p mod b`, the parity opposite b, and, for b even, `a y ≡ p mod 2b` (z even). Here `(a,b)=1` by the determinant and `p∤b`. Thus (1) is exactly `c≡−x` or `−y mod 2b` respectively. The digit `(c+x)/b` or `(c+y)/b` is positive even: besides integrality and parity, all neighbors are positive after the first step, since a step to `d′>0` on F gives `x′=d`, `y′=(p+d′y)/d>0` and likewise on G. This proves induction, and the same check proves necessity. The endpoint bit is

    E = 1, O = 0:     sum of [M at s] over odd s, mod 2.                   (2)

Indeed the parity of the number of G steps is unchanged by exchanging both names and flips for each change of the name on an odd-length suffix.

Call an internal depth **free** when both instructions work. Given at least one, this is equivalent to `x≡y mod 2b`, or just `a²≡p mod b` with modulus strengthened to `2b` if b is even. A free odd depth is black; a free even depth is white. In particular *one* free odd depth lets us specify either endpoint.

## 2. The whole orbit, including the unequal-distance companions

Take `W₂` of ORDER §§4–5 acting on the terminal edge with the initial edge fixed. For any one leg let its **profile** be the sequence of minima on the antidiagonals `i+j=s`. By MIN §1, DIAMOND §1 these are simultaneous on a shuffle. Both proofs apply to E by §1: in particular reversal with exchanged names gives the opposite boundary signs used in the Monge comparison. A shuffle is minimizing iff `b²≤p+ac` at every M, the local flip criterion. On such a shuffle `|a−b|<√p` throughout and `b²≤p+ac` at **every** step, strictly at S (MIN §1). Equality excludes S even as an alternative: `b²=p+ac` gives `2b>a+c` since `|a−c|<2√p`. A tie of the two possible minimum positions at s is exactly equality: it flips that M corner. Ties are isolated from one another and independent.

**Orbit theorem.** Two directed legs belong to the same orbit iff their profiles are identical. In fact (1) with arbitrary choices on that profile and either initial name gives exactly its directed members. With f free internal depths and t ties there are

    2^(1+f−t) distinct ordered word pairs.                                (3)

If there is a black depth, half end at each portal. Otherwise all end at the same one. All have the same total letter length by DIAMOND §2's action identity (the terminal neighbors pay the last digits also for E).

**The possible fold depths.** At any complete-run cut with `x≡y mod 2d`, the position is the **unique** antidiagonal minimum. For `d=1` this follows either from the adjacent determinant and strict convexity along that diagonal or at a boundary trivially. Otherwise set `X=x mod 2d` in `[0,2d)`, `u=d−X`. Then `u²<p`. Indeed if `u≥√p`, either next label is at least `d+u` by the residue, and on a minimum-sum shuffle **of the remaining rectangle** such a rise would propagate to the end by straight convexity or the mixed comparison `b²≤p+ac` (TILT §4). The endpoint 1 forbids this. For `−u≥√p` reverse: the residues change sign and `X>d`, so the centered u changes sign. Each adjacent antidiagonal competitor `d′` satisfies `dd′=p+UV` for one next and one previous neighbor. Here `U≥d+u, V≥d−u`, so `d′>d`. The consecutive differences on the antidiagonal strictly increase (DIAMOND §1), proving uniqueness.

Write `𝒞=[α,β;γ,δ]` for the *original* relative chart, `𝒞=[0,1;1,0] g⁻¹ H f₀` at the two letter prefixes `f₀,g`. White fixes `β=−γ`, black fixes `α=δ` (ORDER). At an aligned pair of runs, meaning their names agree for white and differ for black, let i,j be the numbers of earlier complete runs and advance I,J letters inside the respective runs, allowing endpoints. The fixed-chart condition is exactly

    x−2Id = y−2Jd.                                                        (4)

Indeed the TILT rotation is `S₀^j 𝒞 S₀^(1−i)` projectively with `S₀=[0,−1;1,0]`, equal to `[y,z;d,x]` before these letters. The letters subtract `2Jd,2Id` from the two diagonal entries. At the aligned parities equality of those entries is precisely the indicated fixed-chart condition. Whenever the residues agree we can take `I=(x−X)/(2d), J=(y−X)/(2d)` for their common least residue X. These fit by positivity of the next labels (or the zero-or-positive extended labels on a terminal row, by reversal and convexity). More explicitly, on a row with no further F switch the final F digit t has `td−x≥0`: the extended labels start from zero at the far corner and increase backwards by the recurrence. Similarly on G.

At this cut swap the two remaining pieces, interchanging A,B in them for black. This is the ordinary reflection fold of ORDER §§4–5: at white the normalized chart `N=g⁻¹ H f₀` has trace zero, so `pN⁻¹=N`; at black it is symmetric and `−S₀(pN⁻¹)S₀⁻¹=N`. These involutions take the two portal charts to themselves or exchange them respectively. The terminal edge changes by the reflection with matrix `f₀ g⁻¹ H` or `f₀ S₀ g⁻¹ H` respectively, acting with conjugation as there. This uses only matrix identities, including from E to O. In run digits the first new F digit is the old G digit plus `(x−y)/d`, and conversely. Subsequent digits are exchanged. Thus on a shuffle through the position this just switches the tape names **after** it, retaining all subsequent labels: the first new digit on either tape exactly compensates the changed neighbor. Formally one may choose the exchanged sequence by (1), which inductively gives the same positive digits, including by the terminal-neighbor rule if no step remains on a tape. There is no zero-length seam in the interior: `I,J` above stop before the ends unless `X=0` and a terminal extension vanishes, possible together only at the terminal corner (`X=0` forces `d=1`, and a boundary label 1 is a corner by strict continuant growth). At the initial or terminal corner (4) just exchanges the whole pair or changes nothing. The output is independent of the choice realizing (4) since only `I−J` enters.

Conversely **every** separating fold used in ORDER's reduction is of this form. It occurs at a fixed chart and preserves the total number of switches. To see that one can use aligned runs even at a run boundary, add a sentinel initial A and a terminal letter of the required name to each tape. Include those sentinels in the comparison, transforming the terminal ones with the tails. For black rename all letters of the second tape by the opposite name when comparing. The fold then exchanges continuations. If the two left incident names differ and the two right incident names differ, the total switch count changes by two, impossible. Hence choose the aligned runs on the left or on the right, with a sentinel interpreted as the corresponding exterior run. Equation (4) applies and the position is on every minimizing shuffle by uniqueness just proved. Switching that shuffle after this depth keeps it minimizing, since `b²≤p+ac` holds there and everywhere else.

**Conclusion.** The profile is unchanged under all separating folds and exchange of tapes. ORDER §5 reduces every directed member to the same leg up to exchange, proving invariance on the entire orbit. Conversely any change of the initial tape is exchange, and toggling a free instruction is exactly (4) on a minimizing shuffle. This gives transitivity on the choices. Each ordered pair is counted `2^t` times because that many shuffles realize the minima, distinguished by their tape-name sequences; this proves (3) without dividing by the size of any tape-exchange orbit. The endpoint count follows from (2). ∎

**One-fold existence test at any positive cost ν.** For any directed leg its `W₂` orbit contains an O-return iff the leg ends at O or it has a black fixed-chart letter cut as in [ORDER §5 (6)](../z127/ORDER.md). Indeed on an E input a passing cut gives a directed O-return in the same orbit by ORDER's matrix proof, even without reduction. Thus the sentinel argument applies: the cut aligns, (4) gives `x≡y mod 2d` at odd depth, and uniqueness of the antidiagonal minimum puts this black depth on the profile. Conversely if an E input has an O member in its orbit, (2) on the common profile forces a free odd depth; (4) realizes the required cut on the input itself. This extends ORDER §5's cost-one sharpening, where the test is precisely the K4 anchor.

## 3. Shorten in winding, including from the wrong portal

We work on **any** shuffle, not necessarily minimizing. Write the alternate labels as

    k₀=1, 2u₁, k₁, 2u₂, …, 2u_{2ν}, k_{2ν}=1.

Here `k_i≡(−1)^i mod 4` by (1) at `2u_i`, starting from 1. Passage from k to h through `2u` costs one bit:

    0 if u | (k+h)/4;        1 if u | (p+kh)/4.                         (5)

Either choice is allowed when both hold. At an interior k with adjacent `2u,2v` the rule is simply

    C_k(u) = −C_k(v),        C_k(w)={w,p/(4w)} mod k,                   (6)

with division in the unit group. Indeed (1) asks for `k|u+v` or `k|p+4uv`. All these w are units by the determinant and `p∤k`. The sum of the bits is exactly (2). Thus we may take the two approaches from **different orbits**, charging no bit at k, as long as (6) holds. Reversing any approach preserves its bits. In particular at `k≡3 mod 4` the two-switch approaches to a given class are just the actual divisors in it of `(k+1)/4` (bit 0) and `(p+k)/4` (bit 1). The latter may be a divisor in the prescribed class even though **no** divisor in the opposite class exists.

Here is a useful simultaneous rule. Fix **one shuffle** and a collection of cuts at odd labels (i.e. even depths). Replace a piece by a nonempty one with the same end labels. At each end of the piece that is an interior cut of the leg, preserve the C class on the piece's side of that cut. Require a strict saving in switches. The saving is always a multiple of four by the mod-4 rule. Attach the vector in `𝔽₂²`

    (saving/4 mod 2, change of bit sum mod 2).                            (7)

On an odd O-return any nonempty selection of such changes on pieces with pairwise disjoint interiors summing to zero gives a strictly shorter odd O-return. In particular **any three** savings on pieces with pairwise disjoint interiors of one cut collection on one shuffle, each preserving its side's C classes, contain a working selection (linear dependence in two dimensions). Under the same conditions any **two** suffice if each saving is an even winding. This follows by (5)–(6) and linearity; even at a shared cut the classes still match, and all later depths retain their parity. At a minimum, even allowing every competing orbit, every such parity-preserving shortcut must flip the endpoint bit. All intervals cut off by them on one shuffle must therefore share a common interior point, by the interval property. No claim that shortcuts from different shuffles are disjoint in this sense.

**Shortening theorem.** Write `𝔐` for the six Mordell classes mod 840 as in STATUS. Take an odd-cost leg of cost R to **either** portal, at a prime in `𝔐`. Use the following entries:

* `k=3` if `p≢1 mod 3360`;
* `k=7` if `p≡2,4 mod 7`.

In **any** occurrence of k, check the approach from each end, with class `C_k(w)` for last half-label w. Call the end positive if this class consists of squares modulo k, negative otherwise. There is one of each: `(p/k)=1`, `k≡3 mod 4` and (6). The two approach lengths in switches are either both `2 mod 8` or both `6 mod 8`. Call the occurrence **deep** if in the first case the positive end has length greater than two, or in the second case the negative end has length greater than six.

1. In the first case the positive end can be **replaced by length two**, retaining the interface and choosing **either bit**. At k=3 this case holds on **all** of 𝔐, including `1 mod 3360`; only case 2 needs the exclusion.
2. In the second the negative end can be **replaced by length six**, also with **either bit**.

Thus any encounter yields an O-return at odd cost `≤R`, **strictly** less unless the corresponding length was already two or six. In particular with `r` the global odd minimum at O, **no** odd leg of smaller cost to E contains k anywhere, and on **all** odd legs of cost r to either portal it is confined to depths `2,6,4r−6,4r−2` with the indicated signs. This applies even off the minimum shuffle, on the full optimizer collection. For instance, if `r=3` the exclusion for cheaper E legs applies to every cost-one E leg.

Additionally, at **every** prime in `𝔐` except `1 mod 3360` there are both an O-return and an E leg of **cost two**, each starting with power one on one tape. Thus the least positive even cost to each portal is two. If s is the least odd cost to E then `|s−r|≤2`: concatenate with a cost-two E leg, exchanging colors when departing E. In the label list the junction 1 admits S automatically and the endpoint bits add. In particular **every** odd E leg of cost `≤R−4` suffices to shorten an odd O-return of cost R, without the small-label test. In [TWO §1](../z127/TWO.md) this gives `j_A=2` on this domain; a five-step A arm there implies `r≤3`. In particular K4 does so, also directly by `s=1`. Compared with [COST §§2,4](../z123/COST.md) and TWO §1, the `4 mod 5` row rederives a known O donor (`5|p+1`, `5≡5 mod 8`), as do the `9 mod 16` and `17 mod 32` rows. The only additional O range here comes from the direct mod-7 branch at `1 mod 32`, without any further factor test. The cost-two assertion for **E** is additional throughout relative to those statements. This is a sufficient congruence range, not a separation from the union of all their divisor-dependent tests.

**Proof.** For k=3 the positive class has w=1, for k=7 with p as specified each positive class has w=1 or 2. Use `1,2w,k`: both bits in (5) work since `p≡1 mod 8`. For k=3 the negative class is w=2. Here are length-six approaches. A star in the instruction list means *both* choices in (1). Every row is verified by substitution in (1); extra choices may be ignored.

| condition | labels | instructions |
|---|---|---|
| `p≡2,4 mod 7`, respectively `u=1,2` | `1,2u,7,6,5,4,3` | `* M S S *` |
| `p≡4 mod 5` | `1,2,3,4,5,4,3` | `* S S M *` |
| `p≡9 mod 16` | `1,8,7,6,5,4,3` | `M S S S *` |
| `p≡17 mod 32` | `1,2,3,16,5,4,3` | `* S M S *` |

For example the first M uses `7|p+12u`; the final star uses `8|p+15`. The four conditions cover the asserted domain: among `𝔐`, the first leaves 1 and 169 mod 840, the second removes 169 and the last two leave `1 mod lcm(32,840)`. Join any row to `3,2,1` by S at 3. This proves the even-cost assertion, reading from that last end, and shows that both endpoint choices really occur with the initial power one.

For k=7 the path `1,2,3,4,5,6,7` with `* S S S S` gives w=3. This covers `{3,6}` if `p≡2 mod 7`, `{3,5}` if `p≡4 mod 7`. For the remaining negative class use:

| p modulo | labels | instructions | w modulo 7 |
|---|---|---|---|
| 121,289 mod 840 | `1,4,23,42,13,10,7` | `* S M S S` | 5 |
| 361 mod 1680 | `1,2,15,28,17,40,7` | `* S M S M` | 6 |
| 529,1201 mod 1680 | `1,4,15,56,17,12,7` | `* S M S S` | 6 |
| 1369 mod 1680 | `1,120,71,22,17,12,7` | `M S S S *` | 6 |

For instance the three nontrivial M tests beyond the first and last positions here are `84|p+299`, `56|p+255`, `112|p+255` in the first three rows respectively. At 361 also `80|p+119`, and at 1369 use `240|p+71`, `24|p+119`. These are identities on the stated classes, not prime samples. All starred positions have odd depth, all labels are units (`p>120` in `𝔐`; the first possible representative above 1 is 121), and every selected class matches. Applying (5)–(6) gives the assertions. ∎

**Consequence at the central cut.** If `r≥5`, on **every shuffle of every odd leg of cost r to either portal** the middle `d_{2r}` is at least 11 when both tests apply, at least 7 in the domain of the first alone. This is because `d_{2r}≡3 mod 4` and `2r` is outside the four possible depths. No presumption that one of these small values occurs.

**Even on the omitted progression**, for `D=2^v₂(p−1)` we have a weaker negative-side replacement at 3 of length `D−2≡6 mod 8`: use `1,D,D−1,…,4,3`. First take M (`2D|p+D−1`), then S everywhere, with the usual free change at 4. Thus a length strictly greater than `D−2` on that side in the second case still gives a strict odd drop (and the first case needs no change). This dyadic cost for a whole even return is not an improvement over COST §1.

## 4. What the compact starts can actually shorten

Use [BANK §8](../z127/BANK.md), not the separate full-generation theorem. At one of its levels `k≡3 mod 4`, write (G now a coefficient rather than a tape)

    X=(p+k)/4=G Z,        0<u<k/2,       4G u² ≡ −p mod k.

Thus `Z≡−u² mod k`. For **every** positive `a≡u² mod k` with `p∤a`, take

    1, 2G, k, 2a          with M,M.                                   (8)

In powers, this prescribes F starting `G,(Z+a)/k` and the other tape starting Z: take F, other, F. This third position is not a Type II payment: (8) does **not** require `u|Z`.

**Replacement.** Fix one `(G,u)` at this level k. On any shuffle from either end of any odd leg, suppose an occurrence of `2a` with `a≡u² mod k` at depth `h≡3 mod 8`, `h≥11`, has next label c. It suffices that

    c≡−k   or   kc≡−p     modulo 4a.                                  (9)

Replace everything to that position by (8), re-choosing the instruction at the original depth h (now depth 3) by (9). The following instruction, if present, still sees the same `2a,c`. This yields an odd leg saving `(h−3)/4` in winding. It does **not** require k to occur on the old path. It gives O if (2) is even; we can force that choice if both congruences work, if there is another untouched black depth, or if `G|(p−1)/4` (depth one in (8) then allows both bits). On a prime covered by §3's even-cost assertion and at `h≥19`, this always gives a strict odd **O** shortening, using at most two of the saved turns to correct a wrong endpoint. Even without that assertion, on an odd O-return any two such replacements at opposite ends with disjoint changed instructions give a strict odd O shortening: either one works or both together do. The cut instructions include those at `2a`, so e.g. the two depths measured from opposite ends should sum to **less** than `4R`. These claims use (1) directly; (9) is checked with the actual next label, not a projected overlap in a heuristic model.

**Distinct orbits supplied.** Fix `0<ε<.01`, `θ=1/(4√e)` (Euler's e). At each sufficiently large prime `p≡1 (8)` take BANK's one k and its `≥exp(c_ε log p/log log p)` choices of squarefree `G≤p^ε` (`k≤p^(θ+ε)`). For every G and `a≡u² mod k` with `1≤a≤p^(1/2−ε)` the three labels in (8) are below `√p`, including at `a=u²`. Thus each **is the unique minimum on its antidiagonal**: the product with any other entry there exceeds p by the nonadjacent continuant determinant ([CORE §1](../z126/CORE.md) (3), or MIN §1). By [CONTROL §4](../z126/CONTROL.md) we may prescribe (8) from each end independently on an odd O-return of cost `≪_ε p^ε`. The two prescriptions use disjoint runs. Thus changing either `(G,a)` changes the two-color orbit, **even if we allow legs going to E and all their reductions**. For this count we only need **one** level with a root for each of two fixed G's (possibly the same), not BANK's many choices of G. Varying a at the two ends gives `≫(p^(1/2−ε)/k)² ≥ p^(1−2θ−4ε)` different orbits; `≫_ε p^(1−2θ−5ε)` occur at one common odd cost by pigeonhole. This is not a disjoint-path bound. If a common cost for **all** prescriptions matters more, padding is possible: use two copies of the chosen return as outsides, put two copies of a representative of every other distinct cost between them, and add one fixed odd representative inside. The common cost is `2Σ_c c + c_odd = O_ε(p^(2ε))`, summing over the distinct costs c and writing `c_odd` for the fixed representative's cost. The profiles still distinguish the ends. This variant explicitly revisits O.

**Why combine changes?** Here is an exact example with four distinct orbits. Take `p=68329≡289 mod 840` (trial division to 261), `k=11`, and these approaches ending at k:

    L = 1,8,7,26,37,26,7,44,81,10,11       L′ = 1,10,11
    R = 1,8,7,26,37,26,7,8,217,166,11      R′ = 1,34,11.

Join any left approach and any reversed right one at 11. All four lists are profiles: (1) holds and `b²<p+ac` throughout. There is **no** free position: the nine instructions on L are `M M M M M S S M M`, on R `M M M M M M S M M`; the single instructions on L′, R′ are M. The middle instruction at 11 is S in all four. Thus the original is O at five, each change separately gives **only E at three**, even after arbitrary two-color reflections, but both together give O at one. For clarity all tests are on integers: `X=17085=5·17·201`, `C₁₁(5)={5,7}`, `C₁₁(17)={6,4}`. No divisor of `(11+1)/4=3` occupies either class, so even varying the compatible two-switch approaches on just one side cannot restore the endpoint. The actual one is `(5,402,17);(3417,2,1005)` in undoubled powers. Yet at G=5 the compact root `u=2` does **not** divide 3417. This is a soluble example of the bit cancellation, not a claim about a true odd minimum five.

**Gap.** Neither the two-color reduction nor the compact supply gives a reason for a minimum orbit to visit the positions of (9). The arithmetic condition there depends on a single input residue c as well as `a≡−Z mod k`. In particular putting all the prescriptions at a common nonminimum price is not a way of forcing two of them into the same short itinerary. A concrete next test on the unbounded branch is to take the **least odd E cost** and, simultaneously, the O minimum. In the four mod-7 classes of §3 with `r≥5`, either there is no odd leg below r to either portal, or the cheaper E profiles have cost `r−2`, are black-free and omit 3 and 7 on **every** shuffle. In the latter case use **all** their profiles, checking for any arm ending at `2a` as in (9) at `h≥11`: even a wrong-end shortening there contradicts minimality at one portal. There is no lower bound here for the number of such encounters or an alternative Type I transfer on all misses. ES remains open.
