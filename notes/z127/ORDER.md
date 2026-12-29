# ORDER — the least corner product and the order of the arms

## §0

Result: Two occurrences of one exact chart on one positive return are always ordered, even at **formal letter cuts**; at the unrestricted odd minimum all its signed charts are distinct.

Label: PROVED rel. [EISEN](../z114/EISEN.md) §§5,6,8,10 (positive cone, character, realization, cost), [SPLICE](../z120/SPLICE.md) §1 (normalized tapes, relative charts), [TILT](../z124/TILT.md) §1 (continuants and rectangle positivity).

Scope: At one prime `p≡1 (4)`. A property of all positive returns and a restriction at the *unrestricted* minimum, not a way of forcing a second return, winding one, Type I or ES.

Review: none

Triage: NULL (structural)

STATUS delta: none

| Screen | Here |
|---|---|
| F1 odd squares | The odd input uses the nontrivial sheet character of EISEN (5), unavailable on units at an odd square. |
| F2 numerator 8 | Two width-two shears give four. The extra parity condition for 8 in EISEN §6 is not imposed or preserved; no 8-payment at 241, and 131 outside the prime class. |
| F3 composites | The prime overlap graph and character supply are used at primes. The continuant calculation alone would not exclude 4545's odd three without a formal one ([MIN](../z126/MIN.md) §4). |
| F4 restricted | Winding one at O pays full Type II, not just ★ or symmetric `II₁`. At 3361 the unrestricted minimum is one despite the `II₁` miss. No bound on a symmetric or specified-center minimum is assumed. |

## 1. No inverted self-meeting

Use normalized positive tapes F,G with `H F=G H`, where

    A=[1,0;2,1],   B=[1,−2;0,1],   H=[0,1;p,0],   E=[0,1;1,0].

Each nonempty return has both tapes starting and ending A and using B. Its winding ν is one quarter the total switches. Use the actual SL₂ lifts of words. At **any** two prefix lengths in letters, write `f,g` for the prefixes and `N=g⁻¹ H f` for the chart (`E N` in the original coordinates). Projective equality of these charts suffices for exact equality by the upper-right entry mod 4. A matching pair of charts permits exchanging the continuations. Compare [DIAMOND](../z126/DIAMOND.md) §7 and [TIES](../z126/TIES.md) §§9–10; there is no overlap or retiming condition here.

**Theorem.** On one return, at any cost, two cuts with the same chart are coordinatewise ordered. At the least **odd** winding r, even allowing a meeting at the base, the *signed* charts are injective on the entire letter grid of each return. Here the signs at a common chart agree iff `χ(f₁ f₂⁻¹)=+1` in EISEN (5).

**Insertion calculation.** For a positive nonempty word W let `K(W)` be the negative continuant of its run lengths doubled; let `k(W)` omit both exterior digits when W is mixed from A to A. These are `|W₂₁|,|W₁₂|` respectively for such mixed words. Duplicating any nonempty consecutive block of a mixed A-to-A word strictly increases K and does not decrease k. For a pure block this just lengthens a run. For a mixed block split it as `X₁ X₂` at an internal switch. Doubling inserts `X₂ X₁` at that switch, keeping the old runs intact. Inserting a digit 2 into any gap strictly increases a continuant: dividing the gain by the two flanking continuants gives `(1−u)(1−v)>0`, with u,v the ratios obtained by deleting the nearest digit on the respective sides (zero at a missing side). Increasing a digit also strictly increases the continuant by the positive cofactor.

Conversely suppose that **deleting** a nonempty block X from a mixed A-to-A word, still leaving such a word, does **not** decrease K. Both flanks must be present with the same adjacent letter: otherwise adding X back just inserts digits or increases old ones. Write the two flanking doubled powers as a,b, the more distant ratios as u,v, and put `L=a−u>1, R=b−v>1`. After dividing out the two distant continuants the deletion result is `L+R` by merging. If X only extends that run it cannot qualify. Otherwise the original gives

    K(L+e, S, R+h),

with e,h nonnegative even extensions of the flanks, and S the remaining nonempty list of doubled digits of X. The same insertion monotonicity holds inside the two real endpoints greater than one (the ratios stay below one). If `e≥2` this is at least `K(L+2,2,R)`, exceeding `L+R` by `2(L+1)(R−1)`; likewise for h. If any entry of S is ≥4 the excess is at least `4LR−2(L+R)>0`. Hence X consists of an **odd** number of alternating single letters, both ends opposite the common flanking letter.

**Proof of theorem.** Suppose the cuts are incomparable. At their coordinatewise meet let the chart be N; write X,Y for the nonempty intervening blocks on the two tapes. Equality says

    N X = Y⁻¹ N.                                                     (1)

Recombine. The two outputs double X and delete Y, or delete X and double Y. Both are positive returns since a doubled block survives. On every return `K(F)=p k(G)` and `K(G)=p k(F)` by the matrix equation. Duplication on either tape therefore implies nondecrease of the **full** continuant on deleting the other block. By the calculation, X and Y are alternating unit blocks and the meet and both cuts are complete-run cuts.

Let `i,j` count complete runs before X,Y, `u=i mod 2, v=j mod 2`, `S=[0,−1;1,0]`. Conjugate X,Y to start A by `S⁻ᵘ X Sᵘ, S⁻ᵛ Y Sᵛ`. For odd block length l the result is, up to sign,

    T_l = [l,l−1;l+1,l].

This follows by multiplication, including `T₁=A`. Thus (1) by absolute trace forces equal lengths l. The two signs are identical since the rotated words are identical. In TILT (2) notation `(d,x,y,z)` at the meet, the rotated relative matrix `Sᵛ E N S^(1−u)` is projectively `[y,z;d,x]`. Hence `S⁻ᵛ N Sᵘ` is projectively `[-x,d;−z,y]`. Intertwining `T_l` with its inverse in (1) gives

    y=x,       (l−1)z=(l+1)d.

Since `d>0` we have `l>1`; since `x>0` and `x²=p+dz`,

    x/d > √((l+1)/(l−1)) > (l+1)/l.

But the l consecutive f digits 2 give the positive label `(l+1)d−l x` at their end, impossible.

Finally for ordered distinct cuts the intervening segment is a nonempty circuit of strictly positive winding by [CURL](../z123/CURL.md) §1: the lifted polar angle increases strictly on every letter, also on formal charts; its increment on the circuit is the period in turns times `2π` by deleting it from the return and subtracting the two angle increments (allow the empty result). Equal sheets give even winding difference by [SPLICE](../z120/SPLICE.md) (1). Thus at the odd minimum deletion would leave a smaller odd return. ∎
