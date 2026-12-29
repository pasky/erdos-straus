# CONTACT — disjoint paths on the opposite tape

## §0

Result: At the unrestricted least odd winding and then least J, a repeated projected first-tape gap with a short **directed bridge** on the other tape forces opposite sheets, even without intersection there. A pair of disjoint deletions has a combined cost test. Independently, under CORNERS' high-price hypothesis at exact three, `z=p mod 37` cannot be 16 or 30; for `z∈{7,11,12,21,25,34,36}` the five row-8 corner classes of §2 are excluded without CORNERS (1).

Label: PROVED rel. [EISEN](../z114/EISEN.md) §§5,6,8,10 (positive dictionary, character and periods), [SPLICE](../z120/SPLICE.md) §1 (normalized paired dictionary), [SWITCH](../z121/SWITCH.md) §§1–2 (projected tiles, no wrap), [ORDER](../z127/ORDER.md) §§1–2 (deletion calculation, signed cuts and J). §2 additionally uses [ORBIT](../z128/ORBIT.md) §1, [CORNERS](../z128/CORNERS.md) §§1–3 and [FLAT](../z129/FLAT.md) §§1–2. §2 table CERTIFIED by substitution modulo 124320 (author's scratch Python and independent Opus replay, below).

Scope: At one prime `p≡1 (4)`. A shortening criterion, **not** a proof of supply on an unrestricted minimizer or a proof of ES. The high-price test is for a narrower hypothesis, not a feature forced at that minimum. The table is not exhaustive; Opus searched through label 1200, allowing S anywhere and M only for moduli dividing 124320.

Review: Cross-lab [Opus 5.5](../../data/z131/xreview/REVIEW_CONTACT_OPUS.md) `2fb247170`, ACCEPT-WITH-FIXES on `83375465e`. §§0–2 checked by hand relative to the stated inputs except the g-tree interpretation (explained below). Independent bounded Python: 267,173 individual bridges on sampled threes at 13, 17, 29, 37; §2 congruences, residual class counts and example matrix completions for every arm including four added by the reviewer. Author rechecked all nine rows and class counts by substitution. C1–6 addressed here. No true minimum above one, upstream re-audit, priority check or independent review of these edits.

Triage: NULL

STATUS delta: none

| Screen | Here |
|---|---|
| F1 odd squares | The odd input has negative character, impossible at odd squares by EISEN §5. |
| F2 numerator eight | The two width-two shears give four; no preservation of the even ET multiplier for 8. No assertion for 8/241; 131 outside the prime class. |
| F3 composites | The projected tile and positive cone arguments use the prime setting. No shortening of a formal three at 4545. |
| F4 restricted | A one at O means full Type II, not ★ or symmetric `II₁`; failures at 409 and 3361 respectively do not require a higher unrestricted minimum. |

Fixed p throughout. No averaging, or deduction of a divisor class from its Jacobi sign. A one-turn refit at J would still ask for a divisor of `1+4pJ` equal to `−1 mod 4J/s` with `s²` the greatest square dividing J ([DIAMOND](../z126/DIAMOND.md) §4). The bridge below changes J rather than just changing the factors at J.

## 1. One tape stays put

Use normalized positive tapes `F,G` with `HF=GH`, `A=[1,0;2,1]`, `B=[1,−2;0,1]`, `H=[0,1;p,0]`. Each tape starts and ends A and contains B. Write `s(W)` for switches on W (`s(empty)=0`); the cost is `(s(F)+s(G))/4`. Start with any odd O-return of cost r. A gap means a position between two copies of the **same** letter. For now take two gaps inside interior runs of F of the same name. Suppose their f tiles agree downstairs, i.e. for the literal first-tape prefixes `f₁,f₂` in order, `L=f₂ f₁⁻¹∈Θ=Γ(2)∩Γ₀(p)`. These are different runs by no wrap. Write `f₂=f₁ X`, `s(X)=2j≥2`.

At arbitrary ordered cuts `g₁,g₂=g₁Y` in G, consider

    Z = g₁⁻¹ H L⁻¹ H⁻¹ g₂.                                          (1)

Require Z to be a positive letter word (empty allowed). There is **no** same-cell or simultaneous physical cut requirement. Indeed `L⁻¹` carries the second f tile to the first, so in the normalized g chart the corresponding second tile has word `H L⁻¹ H⁻¹ g₂ = g₁ Z` (SPLICE §1). Thus Z reads the reduced path from the first specified g tile to that tile in the g tree, without requiring the original g paths in the two lifts to intersect. The sign of the shortcut is the sheet change `χ(L)` of EISEN §5. Charge it the integer

    e = s(Z) + 2 − s(Y) − 2j.                                        (2)

Select any nonempty family of such shortcuts on F with disjoint deleted spans, in the same order and nonoverlapping on G. If the signs multiply to + and `Σ e < 8`, then there is a strictly cheaper odd return **or** an odd return at r of strictly smaller `J=F₁₂ F₂₁/(4p)`.

Indeed, delete X on F and replace Y by Z on G. These changes left-multiply the whole words by `L⁻¹` and `H L⁻¹ H⁻¹`, respectively, preserving the equation; letters and lifts can be taken exactly, by congruence of the diagonal entries modulo four. Do them from the last to the first, so that each original initial cut is unchanged. The resulting f word still has its initial and terminal runs and contains a B, since each deletion merges two nonempty flanks of a common name. The result is a nonempty actual return by the paired dictionary. Its character gives odd cost. The f switches drop by `2j` per deletion, and on G we add at most `s(Z)+2−s(Y)`, including both seams. Thus the cost cannot increase: a positive increase needs at least eight switches. On F the two continuants K (full), k (omit the two exterior digits), with doubled runs, both strictly decrease at every deletion. The exceptional deletion in ORDER §1 would require X to start and finish opposite the flanks, whereas it does neither; the same calculation applies to k because both flanks are interior. Thus `4pJ=Kk` strictly drops.

Consequently at the unrestricted odd minimum and then least J every bridge with `s(Z)≤s(Y)+2j+5` requires **opposite** sheets. Any two disjoint bridges in the stated orders with `e₁+e₂≤7` must have `χ(L₁)χ(L₂)=−1`, even if one charge exceeds seven. In particular two bridges each of charge at most seven and with sum at most seven cannot occur this way. This is a joint exclusion across different projected labels: neither shortcut individually has to preserve the parity. The unused case is real in the formulation: with just a single sheet-changing shortcut the output is even, not a candidate for either optimization.

## 2. A small donor check

This check is independent of §1. Assume [MIDDLE](../z127/MIDDLE.md) (6) at exact winding three on the Mordell classes: by CORNERS and FLAT, `p≡1 mod 3360` and `z=p mod 37` is a nonidentity square. Use ORBIT §1: at each internal label b with neighbors a,c the instructions are S if `2b|a+c`, M if `b|p+ac` (strengthen to `2b` if b even); `*` means either. In particular `1,2,c` is free for `c≡3 mod 4`.

    z     p mod 124320    labels              instructions
     7      50401         1,4,15,26,37,4      **SM
    11      84001         1,4,39,74,13,4      *SMS
    12      30241         1,2,19,74,13,4      *SMS
    16      63841         1,2,259,66,5,4      *MS*
    21      43681         1,2,3,4,37,4        ***M
    25      77281         1,2,259,80,21,4     *MMS
    30      57121         1,148,7,6,5,4       M***
    34      90721         1,2,3,10,37,4       **SM
    36     107521         1,2,3,28,37,4       **MM

Check S on the labels and M with the displayed p residue: every used M modulus divides 124320. All labels are positive and smaller than p. Rows 7, 11, 12, 16 are due to [Opus §2](../../data/z131/xreview/REVIEW_CONTACT_OPUS.md). Every arm has a free odd instruction: depth 1 except at z=30, where depth 3 works. On five steps, toggling there flips the last tape but not the parity of the number of g steps, since it exchanges an even-length suffix. Changing the initial tape flips both. Thus one may end on g with odd g count. At label 4 the preceding label is `5 mod 8`; the other neighbor is also `5 mod 8` by their product p modulo 8. This suffices for CORNERS `D₄` in row 8. For z=16,30 the first four steps also give `D₅` in row 7: at 5 the preceding label is `6 mod 10`, hence so is the other neighbor by evenness and the product modulo 5; toggling the free odd instruction exchanges an odd-length suffix, so choose even g count.

The bridge of CORNERS (4) needs only these residues and the tape parities, not the exact allocation between tapes; its break persists and total switches stay 12. Of the 22 residual unordered corner pairs modulo 4320 in CORNERS §2, the five reducing to `{7,211}` modulo 288 are `(7,3091), (211,2887), (1159,2803), (1363,2599), (3667,3751)`. These are excluded by row 8. The other 17 reduce to `{19,163}` modulo 180 and are excluded by row 7 at z=16,30. This does not claim that every possible short donor is listed.
