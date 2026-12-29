# CONTACT — disjoint paths on the opposite tape

## §0

Result: At the unrestricted least odd winding and then least J, a repeated projected first-tape gap with a short **directed bridge** on the other tape forces opposite sheets, even without intersection there. A pair of disjoint such deletions has a combined cost test. At a hypothetical high-price three, §2 gives additional donor tests.

Label: PROVED rel. [EISEN](../z114/EISEN.md) §§5,6,8,10 (positive dictionary, character and periods), [SWITCH](../z121/SWITCH.md) §§1–2 (projected tiles, no wrap), [ORDER](../z127/ORDER.md) §§1–2 (deletion calculation, signed cuts and J). §2 additionally uses [ORBIT](../z128/ORBIT.md) §1, [CORNERS](../z128/CORNERS.md) §§1–3 and [FLAT](../z129/FLAT.md) §§1–2.

Scope: At one prime `p≡1 (4)`. A shortening criterion, **not** a proof of supply on an unrestricted minimizer or a proof of ES. The high-price test is for a narrower hypothesis, not a feature forced at that minimum.

Review: none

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

Require Z to be a positive letter word (empty allowed). There is **no** same-cell or simultaneous physical cut requirement. In the two lifts with the f gaps identified, Z runs on the g tree from the first specified tile to the second; in particular this tests disjoint g intervals too. The sign of the shortcut is the sheet change `χ(L)` of EISEN §5. Charge it the integer

    e = s(Z) + 2 − s(Y) − 2j.                                        (2)

Select any nonempty family of such shortcuts on F with disjoint deleted spans, in the same order and nonoverlapping on G. If the signs multiply to + and `Σ e < 8`, then there is a strictly cheaper odd return **or** an odd return at r of strictly smaller `J=F₁₂ F₂₁/(4p)`.

Indeed, delete X on F and replace Y by Z on G. These changes left-multiply the whole words by `L⁻¹` and `H L⁻¹ H⁻¹`, respectively, preserving the equation; letters and lifts can be taken exactly, by congruence of the diagonal entries modulo four. Do them from the last to the first, so that each original initial cut is unchanged. The resulting f word still has its initial and terminal runs and contains a B, since each deletion merges two nonempty flanks of a common name. The result is a nonempty actual return by the paired dictionary. Its character gives odd cost. The f switches drop by `2j` per deletion, and on G we add at most `s(Z)+2−s(Y)`, including both seams. Thus the cost cannot increase: a positive increase needs at least eight switches. On F the two continuants K (full), k (omit the two exterior digits), with doubled runs, both strictly decrease at every deletion. The exceptional deletion in ORDER §1 would require X to start and finish opposite the flanks, whereas it does neither; the same calculation applies to k because both flanks are interior. Thus `4pJ=Kk` strictly drops.

Consequently at the unrestricted odd minimum and then least J every bridge with `s(Z)≤s(Y)+2j+5` requires **opposite** sheets. And two such bridges with `e₁+e₂≤7` cannot occur disjointly in the stated orders. This is a joint exclusion across different projected labels: neither shortcut individually has to preserve the parity. The unused case is real in the formulation: with just a single sheet-changing shortcut the output is even, not a candidate for either optimization.

## 2. A small donor check

Assume [MIDDLE](../z127/MIDDLE.md) (6) at exact winding three on the Mordell classes: by CORNERS and FLAT, `p≡1 mod 3360` and `z=p mod 37` is a nonidentity square. A numerical arm per ORBIT §1 starting `1,2` has a free first instruction (both choices), hence either endpoint bit. Here are five-step arms ending at 4 with penultimate label `5 mod 8`:

    z     labels
    21    1,2,3,4,37,4
    25    1,2,259,80,21,4
    30    1,148,7,6,5,4
    34    1,2,3,10,37,4
    36    1,2,3,28,37,4

Indeed at each internal label b with neighbors a,c use `2b|a+c` or `b|p+ac` (strengthen to `2b` if b even). In row 30 the 6 gives a free odd-depth instruction (`12|7+5,p+35`), as needed since the first step is not free there. Each terminal 4 has the free residue on joining because `p≡1 mod 8`. Both neighboring residues at the last 4 are `5 mod 8`, so these serve in place of CORNERS `D₄` for its row 8: orient the last step on g and choose the parity of the number of g steps odd. In row 30 the first four steps serve also as `D₅` with both neighboring residues `6 mod 10`: choose even g count there. The bridge of CORNERS (4) needs only these residues and the tape parities, not the exact allocation between tapes; its break persists and total switches stay 12. Thus 30 is excluded via both rows; for the other four values the conclusion so far is only exclusion of the row-8 classes.
