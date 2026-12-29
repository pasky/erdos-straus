# Hostile cross-lab review: z132 PUSH at da8854de0 (§6 append + §0 edits)

Reviewer: Opus (Claude), independent of the Astra author. Object: `git show da8854de0:notes/z132/PUSH.md`,
diff `cf719fe83..da8854de0`. The diff touches **only** `notes/z132/PUSH.md` (+23/−5): the §0 Result/Label/Scope/F4
edits and the new §6. No scripts or data are in the diff, so none were reviewed.

**Verdict: ACCEPT-WITH-FIXES.** All mathematics in §6 checks, by hand and by exact replay. The required fixes are about
framing and scope only. Triage NULL and STATUS delta none are confirmed. No CLAIMED proof, and no major flaw.

## 1. Line-by-line checks

**Denominator identity (8). Correct.** Full credit means `a=(u,x/F)=x/F`. With `x=Fd` and `u=dz` the actual gcd is d
and the debt is z. In II (`T=p`), `p+4Fd²z² ≡ p(1+dz²) (mod k)`, using `4Fd≡p`. In I (`T=1`), multiplying by p gives
`p(1+pdz²)`. Since `(p,k)=1` (as `0<k<p`), `k | 1+αdz²` with α=1 (II) or p (I). Then `kh=(4Fd−p)h=1+αdz²` rearranges
to `(4Fh−αz²)d=ph+1`. The derivation uses only directness (`x=(p+k)/4`). In (7) it gives `20G_y−y²=m` and
`d m=5p+1`, so h=5 there. ✓

**Reserved exit. Correct, but classical and independent of the chain.**
* With `m′≡19 (20)`, `m′|5p+1`, `G′=(m′+1)/20` and `d′=(5p+1)/m′`, we get `k′=4G′d′−p=(p+4G′)/m′=(d′+1)/5`, with
  `k′≡−p≡3 (4)` and `0<k′<p`.
* The II lift with `u=d′` is valid because `p+4G′d′² ≡ p(1+d′) = 5pk′`. Its debt is 1, so its minimality is trivial.
* The displayed identity `4/p=1/x′+1/(5px′)+1/(5pG′)` was checked symbolically and by exact `Fraction` arithmetic.
* m′ is disjoint in support from the other primes. In §5.3: B ≤ Z₇ (primes ≤ Z₈), m′∈(Z₇,Z₆], r₀∈(2Z₅,Z₄]
  (also ≡1 mod 5, so it differs from m′ anyway) and m∈(Z₃,Z₂]. In §5.2 all the anchors are of power size. Hence y|d′.
* The probability-one claim follows from the same two-moment argument, with mean ~ (1/8)log w₀ → ∞. All moduli are
  Y^{o(1)}, so even Siegel–Walfisz would suffice.
* Intersecting with §5.2's positive-proportion set keeps a positive lower proportion. ✓

**Sharp residual statement. Correct, and exact over its stated class.**
* With h=5, `N=20F−αz²` is a positive divisor of `5p+1≡2 (4)`, so `4∤N` and z is odd (in both types).
* At z=1, `N≡−1` or `−p≡−1 (mod 20)`, since p≡1 (20) on this branch. So N≡4 (5).
* Divisors of `6·∏(primes≡1 mod 5)` lie in {1,2,3} mod 5, and 5∤5p+1, so z=1 is impossible.
* Attainment at z=3 comes from (7) with a=1, which needs m>9. At large p it is also an unrestricted minimum by §5.1.
* The argument covers **every** direct level and both types. It does not depend on the (3) parametrization. ✓

**Quotient-two remark. Correct.**
* With `M≡7 (8)`, `M | (2p+1)/3`, we get `G=(M+1)/8`, `d=(2p+1)/M` (so 3|d), `k=(1+d)/2=4Gd−p≡3 (4)` and `k<p`.
* The II lift with debt 1 is valid, and its credit `Gd` is divisible by 3.
* Failure ⇔ the prime factors lie in {1,3} or in {1,5} mod 8. This is the subgroup argument in (Z/8)^×≅C₂². ✓

## 2. Independent replay
Scratch dir `/tmp/xr_push_6cvm` (mktemp). The scripts used uv with `ulimit -v 2000000`, ran as one process and took
under 60 s.
* **(A) Brute-force lift census.** For the first 6 hard primes (1009…2689) I enumerated every direct k, every F|x and
  every z≤12, in both types, testing `k | T+4Fu²` directly. Every hit satisfies the equivalent test `k|1+αdz²` (and
  conversely), identity (8) and `gcd(u,x/F)=d`.
* **(B) Residual primes.** There are 119 primes <4·10⁵ in the hard classes with p≡1 (5) and every prime of `(5p+1)/6`
  ≡1 (5).
  * At p=2521 and 14401 (both have m=11 | 5p+1), the full-credit h=5 debts by brute force (z≤15) are exactly
    {3,7,13}, all of type II. **The minimum is 3**, as claimed.
  * At 3361, 6841, 7561 and 12721, `(5p+1)/6` is prime ≡1 (20), so (7) does not apply and there are no h=5
    full-credit lifts at all. This is consistent with the statement's hypothesis.
* **(C) Residue claim.** For all 119 residual p, every divisor N of 5p+1 has N mod 5 ∈ {1,2,3} and 4∤N. ✓
* **(D) Reserved exit and quotient two.** At all hard primes <2·10⁵, every divisor m′≡19 (20) of 5p+1 and every
  divisor M≡7 (8) of (2p+1)/3 yields a direct level, a valid debt-1 II lift and the exact three-term identity. There
  were 369 m′ instances. The mod-8 failure criterion matches brute-force divisor search at every such p. ✓
* The F4 test primes 409, 2521 and 3361 have no divisor ≡19 (20) of 5p+1 (409 by hand: 2046=2·3·11·31). So "no
  prediction" is accurate.
* 90 of the 119 residual p<4·10⁵ also fail the quotient-two exit, so there is no evident contradiction, as the note says.

## 3. Required fixes (by location)
1. **§0 Result (§§5–6), clause "one can also reserve a classical payment to finish at one".** As written, this reads as
   if the chain reaches ES at almost all hard primes. State it plainly instead: the payment is a standalone classical ES
   identity at those p (§6 itself says "it would work without any of the earlier levels"). The chain contributes nothing
   to it, and ES at almost all p is classical (Vaughan-type exceptional sets), not new. Also mirror this in the Scope
   phrase "or proof of ES in general".
2. **§6 quotient-two paragraph.** Add the same disclosure: this "payment of 3" is again a standalone classical identity
   `4/p=1/(Gd)+1/(2pGd)+1/(2pG)`, which needs no preceding level.
3. **§6 residual statement, "does not assert a positive density".** This understates what is known. By §6's own reserved
   exit, almost all hard p have m′, and residual p (p≡1 mod 5) cannot have one. So the residual inputs have relative
   density **zero**, and the note should say so. As it stands, the sharp statement could be read as describing a typical
   obstruction rather than one on a thin set.
4. **§6 wording, "even if one requires each candidate to minimize without restrictions".** Adding a restriction cannot
   lower a minimum. What is meant is "and 3 is attained by a lift that is also the unrestricted minimum at its level (at
   large p, §5.1)". Make this explicit, including the large-p dependence.
5. **Priority/attribution.** The z=1 exclusion repeats the residue computation in [z127 WILD] §2 (first bullet: a
   divisor ≡4 mod 5 of 6m pays unless all prime factors are 1 mod 5). Label it a reformulation for full-credit h=5
   lifts in both types, not a new obstruction.
6. **Minor (F4 row).** "a classical divisor condition at large p": the identity holds at every p. Better: "it fails at
   409, 2521, 3361 (checked)".
7. **Label line.** Name §6's residual statement as PROVED, elementary (attainment uses §5.1 at large p). It does not rest
   on BV.

## 4. Coverage, and what was not checked
* **Covered:** all of the diff, including §6 in full, and §5.1's attainment claim as used by §6. Small cases were
  replayed exactly. Supports and disjointness in §§5.2–5.3 were checked as needed for the m′ addition.
* **Not re-reviewed:** §§1–5 beyond these interfaces. In particular I did not recheck the §2 GRH supply, §3's reliance
  on THREE/MESH/SIDESTEP/Hughes internals, or the §5.2 BV bookkeeping. The checks of the lemma's bound (2) and of
  sufficient largeness are asymptotic only; the small-p replay checks the full-credit census, not unrestricted minimality.

**Triage:** NULL (confirmed). **STATUS delta:** none (confirmed). Nothing in §6 bears on ES beyond classical families.
