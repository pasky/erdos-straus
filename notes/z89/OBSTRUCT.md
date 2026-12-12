## §0
Result: For p≡1 (24) prime the canonical tests over all negative seeds capture every Type II triple; any hidden Type I triple has 4x−p>2√p at its smallest denominator and the prime-factor restrictions of §11. The §7 signed lift and refactoring escape failed lifts at 329617, 1724209 and 183783601. Label: PROVED (elementary and quadratic reciprocity; §11 rel. `notes/z84/GEOM_LATTICE.md` Thms 1, 3(b)); EVIDENCE (finite tests)
Scope: The mark theorem and all forced sign supplies are for primes p≡1 (24). Necessary consequences of a hypothetical prime failure; neither a global obstruction at an actual prime nor a proof of ES. No supply theorem for a payable triangle.
Review: cross-model (Opus `data/z89/xreview/REVIEW_OBSTRUCT_OPUS.md` at 8e5a353c8, §§1–8 at 757cd719c, clarifications applied; `data/z89/xreview/REVIEW_OBSTRUCT_R2_OPUS.md` at 0106cc710, §§9–10 at ec162be0d; `data/z89/xreview/REVIEW_OBSTRUCT_FINAL_OPUS.md` at 5587a02f0, §11 at f619ea843).
Triage: NULL
STATUS delta: none

## 1. Three linked windows, not a prime T1

Keep a prime p≡1 (4) fixed, M=(p−1)/4. At any positive k≡3 (4), with p∤k for X, consider

    C_k=(k+1)/4,  X_k=(p+k)/4,  Y_k=(pk+1)/4.

The X and Y levels aim at Type II and Type I respectively (as in `notes/z81/B2_DUALITY.md` §1). If u,v are divisors of X_k or both of Y_k with u+v=0 mod k, divide by their gcd (prime to k) to get u′v′ dividing the corresponding budget N. For X_k, the remainder after 1/X_k is k/(pX_k), for Y_k after 1/(pY_k) it is k/Y_k. Thus writing L=pX_k or Y_k respectively, the two completing denominators are `(u′+v′)L/(k u′)` and `(u′+v′)L/(k v′)`. We use full divisor ratios, not just individual primes.

**Incidence.** Start by asking only that r|X_q and S|C_q and `r+S=0 mod q`, a *mixed* pair not assumed to be a solution. Write

    A=C_q/S,  T=(r+S)/q,  B=X_q/r,
    q=4SA−1,  Q=4TB−1,  h=4AT−1.

Then all three levels and the following factorizations are forced:

    p=qQ−4SB,   r=qT−S=hS−T,   s=QA−B=hB−A,
    X_q=Br,     X_Q=Ss,          Y_h=rs,
    qh=4Ar+1,   Qh=4Ts+1.

These are identities by multiplication, with r,s positive. Conversely the same incidence is reached from **either** X end or from the Y level: if `r|Y_h, T|C_h, r+T=0 mod h`, put `A=C_h/T, S=(r+T)/h, s=Y_h/r`. Since `4rs=1 mod h`, `s=−A mod h` so `B=(s+A)/h` is integral. This recovers the display. Thus mixed pairs at either family can be propagated into the other, including the complementary divisor at Y. All variables are allowed to move. We have `p≥(5/9)qQ` by `4SB≤(q+1)(Q+1)/4`, so q,Q<p; also `p≥(4A−1)(4T−1)−4` (minimize in S,B) implies h<p even at A=T=1.

**Sign.** In fact both r and s are nonresidues at p. Since `r|X_q`, quadratic reciprocity gives `(r/p)=(r/q)` (Jacobi on the right): for odd factors use p≡−q, and if 2|r then q≡−p mod 8. Also `(S/q)=1` since `4S|q+1` (reciprocity and the supplement at 2). Thus `(r/q)=(−S/q)=−1`; similarly for s. In particular these incidences are impossible at odd squares n on levels coprime to n: the same calculation with Jacobi symbol (r/n) would give −1, though gcd(r,n)=1 forces +1. This uses actual divisors: no implication from a genus average or a bounded Brauer test (`Z56_PRIMET1.md`, `notes/z76/DISPROOF_DEEP.md`, `notes/z77/DISPROOF_KUMMER.md`).

## 2. Simultaneous restriction at every incidence

Reduce **both** ratios

    A/B = (q+1)/(qQ−p),     T/S = (Q+1)/(qQ−p).

These are independent of how any common factors are assigned to S,B. If **any one** of the four reduced entries divides M, we have a positive integral solution. In particular an all-miss prime must pay for four large entries, not just one large parameter. For λ the least positive integer not dividing M, this would require `S,A,T,B≥λ` and `p≥5 λ⁴` at every incidence (`q≥3SA`, `Q≥3TB`). This does not preclude an empty incidence set.

*Proof.* The four tests are

    B | MA  ⇔  B | SA²,       S | MT  ⇔  S | BT²,
    A | MB  ⇔  A | B² r,      T | MS  ⇔  T | S² s.

Indeed `M=Br−SA=Ss−BT`; reducing the corresponding expression gives all four. For the first two, `D=SB` divides `C_q²` or `C_Q²`, respectively, and `4D=−p` at that level. In general if `D|C_k²`, `4D=−p mod k`, split D into two factors dividing C_k to obtain two divisors of C_k with ratio `D/C_k=−p mod k`. Hence two opposite divisors of p C_k, completing after 1/(p C_k) since the remainder is k/(p C_k). For the third test, `D=Ar` divides `X_q²`, with `4D=−1 mod q`. Its divisor ratio `D/X_q=−1/p mod q` gives opposite divisors of p X_q and completes after 1/X_q. The fourth works at Q. This is the Type II and I payment, respectively, in one incidence. These are sufficient tests, not necessary tests for solving the three levels by another split.

The two asymmetric failures in each ratio are genuinely different: e.g. after reducing A/B, a prime with `v_ℓ(A)>v_ℓ(B)+v_ℓ(M)` and another with the opposite strict inequality are both required. One cannot charge their cost twice across *different* ratios without controlling the overlaps.

## 3. First stress test

`p=1724209` (a prime (★) zero) admits `(S,A,T,B)=(9,7,14,123)`. All three labels `251,6887,391` are negative at p; `r=3505,s=48086`. Nevertheless even testing **all four** direct budgets `X_k,Y_k,pX_k,pC_k` for opposite divisors at *each* of the three labels gives no hit. Moreover there is no other incidence sharing any of the three labels, even on switching roles. This does not obstruct ES for p. For completeness, enumerate all incidences up to swapping q,Q by `3≤q≤√(9p/5)` and the divisors r of X_q: necessarily S is the least positive residue of −r mod q, so nothing else is free. See `scripts/z89_obstruct.py` (single lane, no independent review).

**Open step.** Neither sign nor transposition gives a new payable edge at the isolated triple. A proof needs to force a payable incidence or some exit beyond this closure at the prescribed p. A disproof needs to exclude *all* completions, not only the mixed incidences. In particular p never varied in the argument, but `r|X_q` and `−r mod q | C_q` remain tied (B2).

## 4. Forcing two negative ends: dyadic lift

Here there is an unconditional supply step, instead of assuming a mixed edge. Let p≡1 (24), χ the Legendre symbol mod p, ℓ the least positive nonresidue and q the least **3 mod 4** positive nonresidue. We have `q≤3ℓ<p` (use ℓ or 3ℓ; if ℓ>√p then division of p by ℓ has quotient and nonzero remainder both <ℓ, contradicting χ(−1)=1). There exist positive `Q≡3 mod 4, v<8q²` with

    p=qQ−4v,     χ(q)=χ(Q)=χ(X_q)=χ(X_Q)=−1,   χ(v)=1.

If `3∤q`, we may take `v<32q`. Compare the first identity in §1: here S=B=1, but there is a price v. With `A=C_q, T=C_Q, r=X_q, s=X_Q, h=4AT−v` the other identities become

    r=qT−v=h−T, s=QA−v=h−A, 4rs=ph+v, qh=4Ar+v, Qh=4Ts+v.

In particular `v|A²` or `v|T²` is an actual Type II hit by §2's `D|C_k²` decoder. The third budget is **not** Y_h unless v=1. It is not permissible to apply the Type I decoder to this shifted level without repair.

*Proof of supply.* Start with `c=−p/4 mod q` in `[1,q)`. If χ(c)=1 take v=c. Otherwise **any** negative integer below q must have a prime nonresidue factor ≥ℓ≥q/3, hence be that prime or twice it; the prime is 1 mod 4 by minimality of q. Remove the possible factor 2 to get d₀ and put m₀=c/d₀. While d_j is negative, set

    d_{j+1}=(d_j+q)/4,    m_{j+1}=4m_j.

The negative d_j are primes 1 mod 4: initially by construction and subsequently since the new integer is <q/2, precluding twice such a prime. Also `m_j d_j≡c mod q`, so `(d_j,q)=1`, and a negative d_j has `3d_j>q` strictly. The positive integer `3d_j−q` divides by four at each such step. Thus the chain ends at some J with χ(d_J)=1 and `4^J≤4(3d₀−q)`. If m₀=2 use d₀<q/2, otherwise d₀<q, to get `m_J<8q`. If 3∤q then `d_{j+1}≡d_j+q mod 3`, so at most two successive negatives occur, as 3 is positive. Take `v=m_J d_J` and `Q=(p+4v)/q`. Now χ(v)=1 since m_J is dyadic, and χ(Q)=−1 by reduction mod p. This proves all four signs; the identities are elementary.

**Unpaid even after rerooting.** At `329617` one gets `q=11,c=5,d₁=4,v=16,Q=29971`; neither q nor Q allows any of the four full exits in §3. The same is true at `1724209` with `(q,v,Q)=(23,8,74967)` and `183783601` with `(19,9,9672823)`. Conversely at `7909441` the lift from c=13 at q=23 gives `v=36=A²`, hence a genuine hit. This is not a new assertion of ES for these primes. The lift enforces a global coupling via the least sign, not an obstruction to other solutions.

## 5. Checkpoint screens

Replay from the repository root: `ulimit -v 1000000; timeout 30 uv run --offline --no-project python scripts/z89_obstruct.py`. Trial division, literal divisor residue sets, no external tables except the indicated `data/z58/screens` inputs. §4 itself is pointwise and does not depend on these runs.

| Screen | Outcome |
|---|---|
| F1 odd squares | No least negative ℓ; the unit mixed incidence also contradicts §1's Jacobi sign. |
| F2 numerator 8 | The sign alone would not force an 8-slot. The identity `q+1=4SA` and the resulting integral budgets use 4, and the lift preserves 3 mod 4, not 7 mod 8. Literal smallest-denominator tests confirm failure at 8 over 11,17,131,241. Six 1 mod 24 inputs from `r8_zeros_1e10` exercise §4 only for numerator 4. |
| F3 composites | The proof uses primality (e.g. nonzero remainder in the least-sign bound); no assertion on `composite_zeros_le8e6` or strict Type II at 4545. |
| F4 line zeros | §4 checks the 14 star zeros and 30 G-star zeros in 1 mod 24. No reliance on a fixed cofactor or on success of either line. 1724209 gives failures of both proposed sufficiency tests. |

**Assessment (B1–6).** The ratio prices constrain *every* mixed incidence, not a local model for p. No signed reflection, pooled factors, fixed menu, averaging over p, or claim that parity or a positive main term supplies divisors. A proof still needs the exact tied factor or an exit off its own incidence. Next: allow new decompositions at the shifted `ph+v`, and seek a strict decrease in v by refactoring either end before returning. Reducing v modulo q alone loses the sign at Q already at 329617.

## 6. R1b: the defect can always be removed — at a price

First a caution. If one keeps `r′s′=rs` exactly and reroots by `q′=4r′−p, Q′=4s′−p`, the new `(q′Q′−p)/4` differs from v by `p(r+s−r′−s′)`. Thus **no strict positive decrease below p** can come from that raw refactor alone. Instead use both factorizations, of `rs=(ph+v)/4` and of v. Write `[z]` for the representative in `[1,p)` of a nonzero residue; fractions in brackets are evaluated in the field.

**Rule (PROVED).** For every `D|rs, u|v` such that `χ(Du)=−1`, put

    R=[D/u],     E=[(rs/D)/(v/u)],     H=(4RE−1)/p,     k=−p mod 4R (least positive).

Then `χ(R)=χ(E)=−1`, H and k are positive levels 3 mod 4, and

    Y_H=RE,        R | X_k,       kH=1 mod 4R.

Indeed `4RE=1 mod p`; positivity and the two congruences follow directly. No sign hypothesis on the individual primes assigned to either side. To decrease to any intermediate `v′|v` of positive character, do the same with u and `(v/v′)/u` for `u|v/v′`: `4RE=pH+v′` with both signs negative (H need not be positive for arbitrary v′). Canonical reduction by p is essential. The resulting level is generally **not** the old h, and `p=kQ′−4` is not asserted. In particular removing v here is not a descent to the S=B=1 case of §1.

**Joint all-miss restriction.** At every factor allocation in this rule each of the following three divisor sets must be disjoint from its negative, taken modulo the indicated level:

    divisors of RE mod H;      divisors of p X_k mod k;      divisors of p C_k mod k.

The equations after the first denominator are as in §§1–2. Here `X_k=R ceil(p/(4R))` is prime to p, and `C_k<p` since `R<p`. Moreover the old factor split can be varied **inside** this restriction: for any positive-character prime l separating the two sides of the allocation one can move it across and enforce the three tests also at `[lR]` or `[R/l]`. Products of any two negative factors on the same side likewise. This does not claim that factors can be reused. Just testing the existence of negative divisors, even after the exact decrease to v′=1, is insufficient.

**Nonvacuous refactoring, finite.** Use v=`m·[−p/(4m)]_q`, with the bracket now mod q, skipping nonunits m mod q and nonpositive characters of v. Test all D negative and u positive in character (a subset of the rule). The first successful allocations in the replay (SymPy divisor order) for the three sterile inputs are

| p | m | v | D | u | R | E | exit (first denominator) |
|---|---:|---:|---:|---:|---:|---:|---|
|329617|2|16|39|4|82414|270455|X at 39, `82414`|
|1724209|3|54|37483|54|1118237|69|Y at 179, `133037126667777`|
|183783601|1|9|74|1|74|148392840|Y at 239, `2018140616838446160`|

In particular at 1724209, `s=449796=12·37483`; the new Y-level uses a private factor of the *new* shifted product, not just rearrangement of r. At this input `m=2^j`, `0≤j≤14` all miss or are skipped, then `j=15` gives X at 79. So it is worth leaving the dyadic chain even if one can restore the signs on it.

**Replay and screens.** `(ulimit -v 1000000; timeout 60 uv run --offline --no-project --with sympy python -m scripts.z89_obstruct_lift)`; SymPy 1.14.0 divisor lists, exact Fraction checks of reported triples, one lane. At m=1,2,3 the same tests pass the near-square `1299601=1140²+1` via X at 559 and `7623960367129=2761152²+25` via X at 693087306103, also `4189609,322030801,3153419441929`. For `p≡1 (24)` in the F4/F2 panels they pass all 14 star zeros and the 6 R₈ zeros (numerator 4 only), miss `2094481,4617649` among the 30 G-star zeros. F1, F3 and the full 8/n controls as in §5. The tiny multiplier cutoff is an experiment, not a proposed universal bound.

## 7. A simultaneous sign theorem for every mark

Return to p≡1 (24), q and ℓ as in §4. All signs are at p. Write `L(q)=log(3q) (log log(9q))²`. The implicit constants are absolute.

**Lemma.** For **every** unit a mod q there is an integer `w≪q L(q)` of positive character representing a. More precisely one can take `w=m d_m`, `m≪L(q)`, where `d_m` is the least positive residue of a/m mod q. For `3∤q` one can take `m≤32`.

*Proof.* The dyadic proof in §4 used only that c was a unit, so handles `3∤q`. If `3|q`, we must have `q=3ℓ`: q/3 is negative and q≤3ℓ. In particular ℓ≡1 mod 4. We prove that all `d_m` for units m≤H cannot be negative when `H=⌈C L(q)⌉` for sufficiently large absolute C and q≥q₀(C) large enough for H<ℓ=q/3. Then m itself is positive in character. Bounded q are covered by §4 with an enlarged constant.

Assume joint negativity. By §4 we have the exact pattern

    d_m=e_m ℓ+g_m,    e_m=1 or 2,    0<g_m<2ℓ,
    d_m/e_m a negative prime 1 mod 4 strictly above ℓ.

Indeed take e_m=1 for odd d_m and 2 for even d_m; equality to ℓ is excluded by coprimality. If `2m≤H` then **`g_{2m}=g_m/2`**. For even d_m this is ordinary halving; for odd d_m the new residue is `(d_m+3ℓ)/2`, even since d_m and ℓ are 1 mod 4. Consequently the largest power of 2 at most H/m divides g_m.

Here is the constraint across chains. If `4m j²≤H` with m,j units mod q, then

    g_m=j g_{mj}.

Indeed their difference is a multiple of ℓ by the residue equation, and also of the largest dyadic power ≤H/(mj), strictly greater than 2j. Its absolute value is <2jℓ. Therefore every g_m is divisible by the lcm of all units j through `√(H/m)/2`. For any real U sufficiently large the lcm of units up to U is `≥exp(c₀ U)` with absolute c₀>0: the unrestricted lcm contains the largest binomial coefficient of row `⌊U⌋` by the factorial valuation formula (each prime-power floor difference is 0 or 1), and deleting 3,ℓ loses at most U².

Now take `m≤H/(K log² H)` a unit, K a sufficiently large absolute constant. Both g_m and g₁ are divisible by the same lcm through `√(H/m)/2`, exceeding 2H. Therefore `g₁−m g_m`, again a multiple of ℓ, vanishes. Hence g₁ itself is divisible by every such m. Applying the same lcm estimate again gives `log(2ℓ)≥c₀ H/(K log² H)`, impossible for the stated choice of H and large C. This proves the lemma.

**Corollary.** For **every** prescribed positive-character t coprime to q, apply the lemma to `a=−p/(4t) mod q`. Then `v=tw` supplies §4 with `v/t≪q L(q)`. Thus there is no sign obstruction to marking any desired product of positive factors in the defect, even without taking arbitrary multiples of p. In particular in §6 taking `u=t` realizes `[D/t]` for every negative divisor D of the original r, and also for every negative divisor of the new s. Unlike the dyadic-only procedure this is simultaneous in all requested factors of t. This controls the signs and cost, not H or the needed divisor class.

**Self-attack.** Without a cost constraint all negative R can be reached even more simply: use `D=r,u=v`, taking v congruent to `r/R mod p` and `−p/4 mod q` by CRT. This is not a forcing argument. The new issue is whether the marked, low-cost products must contain a split giving opposite divisors at one of their *actual* coupled levels. There is no averaging over p, and no implication from subgroup generation to a budgeted split.

**Example for the cross-chain argument.** At `54211053961`, `q=123=3·41`, a=89. The successive defects a mod q are `89,212,335`; the first two are negative and the third positive. In particular m=5 gives `d₅=67` and reaches 335, whereas the §4 dyadic iteration `89→53→44` reaches 704. Checked in the §6 replay. This concerns signs only.

## 8. Which signs can really block descent?

Distinguish two tests at **any** cost v positive and coprime to p. Set `N=p+4v`, allow all `N=qQ` with both q,Q positive 3 mod 4 (no least assumption here).

1. If χ(v)=1, failure to obtain **two negative ends** at this cost is equivalent to: either every prime factor of N is 1 mod 4 or every prime factor of N is positive in character. Indeed if N has a 3 mod 4 prime, it is itself a possible end; any negative prime 1 mod 4 can be multiplied into that end, if the latter is positive, to make a negative end. The other end then has the same sign. When χ(v)=−1 the two ends automatically disagree.
2. More strongly, the **division** in §6 needs neither sign on v or on the ends. Both resulting R,E are negative whenever `χ(Du)=−1`, by `4RE=1 mod p`. For a given split, such a choice exists iff at least one prime factor of `v·X_q·X_Q` is negative: just take one such prime in D or u, the other variable being 1. Thus joint inability even to orient a defect-one refactoring over **all** splits of N requires either no 3 mod 4 prime or that **every** prime factor of

        v N ∏_{k|N, k≡3 mod 4} X_k

   be positive in character. This condition is also sufficient for inability in the latter case: any split is included. Necessity of positivity at the primes of N follows as in (1), since every eligible k must have `χ(k)=χ(X_k)=1`. No pooling across v is used.

Consequently a global sign obstruction to making this *particular* decrease is impossible: take the original q and `v=c<q` in §4, then `χ(X_q)=−1` suffices even without lifting. This does **not** make §7 redundant: the latter keeps both original negative ends, while prescribing arbitrary positive marks simultaneously. At `329617` even the unsigned `v=5` gives an exit via `D=661,u=5,R=131979,E=374,H=599`. At `1724209` the full test at `v=c=8` still misses. The script's `full, least c` uses the full §6 sign allocation at the specific split from q, not every split of N.

**Gap after R1b.** A proposed all-miss prime must defeat the three exact tests in §6 for all these representatives, despite the ability to impose small marks and redistribute every factor. It need not satisfy the much stronger all-positive condition in (2), which only characterizes the failure to get a *test*. The missing step is forcing the divisibility on a tested row, not another sign. One candidate next move is to couple the two carries: for `D=r,u=t` the row satisfies `4tR=q+p a, qE=t+p b` with `qH=4Rb+a, tH=aE+b`. A descent would need to force a payment using a,b jointly or shift D to a proper factor while improving one carry without losing the other.

## 9. R2a: Contract both carries, keeping both reduced residues

Work at the same prime p, now starting at **any** negative `1≤R<p`. Complete the row symmetrically:

    E=[1/(4R)],  4RE=pH+1,
    m=ceil(p/(4R)),   n=ceil(p/(4E)),
    k=4mR−p,          l=4nE−p,
    c=mH−E,           d=nH−R,            W=(4cd−1)/H.

Here l is a label, not the least nonresidue ℓ. Thus `X_k=mR, X_l=nE, Y_H=RE`. With `k,H` the **least** positive representatives of `−p,−1/p mod 4R`, the price c of the single edge is `(kH−1)/(4R)`. The coupled price W is symmetric, and satisfies

    kH=4Rc+1,  lH=4Ed+1,   pW=kl−4mn,
    k+W=4nc,   l+W=4md,    RW+n=kd,   EW+m=lc.        (9)

All are direct identities, with `0<c<H, 0<d<H`: for example `kH>1` gives positivity and `m<p/(4R)+1` gives `c<H`. Hence W is a positive integer 1 mod 4, and

    n=ceil(R/H),   d=−R mod H,   W=4n c−k=(k d−n)/R < 12R.         (10)

Indeed `k,H<4R`; if H>R then d=H−R<3R, else d<H≤R. One can also compute `n=ceil(k/(4c))`, since `0<W<4c` by (9) and `kH=4Rc+1, n−1<R/H`.

**At the bottom.** W=1 is exactly §1 with `(S,A,T,B)=(n,c,d,m)`. Conversely that incidence is canonical since `4r>q,4s>Q` and `0<A,T<h`; hence its labels and factors give this row. All four simultaneous exclusions of §2 apply, but isolated nonpaying bottoms really occur (§3). At general W the two Type I tests

    c | m²R    or    d | n²E

still pay, equivalently `c | m(p−W)/4` or `d | n(p−W)/4` by (9). For the former `cR|X_k²` and `4cR≡−1 mod k`. There is no presumption that solving ES for W lifts to p.

**Double reduction (PROVED).** Move from R to a negative divisor Z of R. Replacing R by Z keeps an actual divisor on both old budgets `X_k,Y_H`, but does *not* keep the canonical labels. The correctly reduced new ones are

    K=k mod 4Z,    J=H mod 4Z,   N=ceil(Z/J),
    W_Z=(K(NJ−Z)−N)/Z.                                            (11)

This follows from (10) since the two least residues reduce together. It applies also with E,l in place of R,k. Thus there is a contraction whenever `K(NJ−Z) < Z W + N`, in particular at any negative prime of either R or E of size ≤W/12. If both reduced labels fail to shrink, the substitution is not necessarily useful. For general negative Z dividing `X_k` but not R, recompute J by inversion; for `Z|Y_H, Z<p` recompute K. No reduction of p itself occurs.

**Three full misses.** For the §8 least-c tests, use the indicated allocation R (or interchange R,E), then apply (11) to `Z|E`. All three allow strict contraction to W=1 and integral splits at the *new* X label K.

|p|R|E|W|Z|K|J|triple|
|---|---:|---:|---:|---:|---:|---:|---|
|1724209|143686|599725|9|23989|2999|7999|431802,1985378385648,248286096|
|2094481|535798|1752990|114365|71|19|15|523625,877378090900,61787189500|
|4617649|1154417|1458205|5|305|51|311|1154425,31984376680950,104866808790|

The order of normalization matters: if one splits the old `RE` as `Z,F=RE/Z` and uses the unreduced H with prices `−F,−Z mod H`, the raw W values would instead be `21993,480001,243781`, **all increases**. This uses fresh factors of the normalized §6 budget (e.g. at 4617649 the row at v=4 gave E=1458205), not an assumption that all factors of the original shifted budget were reused.

## 10. Joint restrictions on actual divisors at a minimum

Under the all-miss assumption, take a negative R minimizing W; or work locally, testing all moves to the canonical pair based at `[Z]` for **each** negative divisor Z of `X_k, X_l, Y_H, C_k, C_l`. The letter p in a full budget may not be used as a seed (its character is zero). The following are necessary conditions if **none** of those moves decreases W; they do not follow from a mere miss at the original row. At any negative seed the labeled exit tests themselves use all divisors, irrespective of sign.

**X slopes.** For every negative `Z|X_k`, set `b=−1/(4Z) mod k` in `[1,k)`. Then

    4 ceil(k/(4b)) b − k ≥ W,                         (12)

strict if `k>4Z`. In particular if `W≥k` then every such b satisfies `b≥(k+W)/4`. The same holds at l. Proof: `X_k=mR<p` since for `m=1` it is R, otherwise `R<p/4` and `mR<p/4+R`. Put `M′=X_k/Z`. At the new canonical pair Z,U, where `U=[1/(4Z)]`, write `J=(4ZU−1)/p`. If we first keep k instead of reducing it, the raw price `M′J−U=(kJ−1)/(4Z)` is b: positive, correct residue and below k since `J<4Z`. The other carry `d′=ceil(p/(4U))J−Z` is independent of this choice. With `L=4U ceil(p/(4U))−p` the raw coupled price `4M′d′−L` is at least the new W, with equality only if k is canonical. By (9) this raw price is also `4 ceil(p/(4U)) b−k`. Positivity and `kU=pb+M′` imply the ceiling equals `ceil(k/(4b))`. This proves (12); if that ceiling is at least two the left hand side is `<4b<k`.

**Y products.** For every negative `Z|RE`, write `F=RE/Z`, and let `x′,y′` be the positive residues of Z,F mod H. Then

    (H−x′)(H−y′) ≥ c d,                               (13)

strict if either factor exceeds p. Indeed choose the larger factor as Z; F<p. The unreduced pair has prices `H−y′, H−x′` by (10), valid also at `Z>p` because `ceil(p/(4F))=ceil(Z/H)` (the subtracted term is `1/(4FH)`, and Z/H is not integral). If `Z=Z₀+jp`, `j≥1`, put `n′=ceil(p/(4F)), L=4n′F−p, d₀=(L Z₀−n′)/p`. The raw second price is `d₀+j L` and its m is 1. Thus the raw W less the reduced W equals

    4(j L − (ceil(p/(4Z₀))−1)d₀) > 3L,

since `d₀<L Z₀/p`. For factors below p equality of raw and reduced costs is automatic. This proves (13) by comparing the raw cost `(4(H−x′)(H−y′)−1)/H` to the original W.

**No factors in an explicit interval.** With x,y the residues of R,E mod H, R has no positive-character divisor t>1 with `x < t y < H`; likewise after swapping R and E. Otherwise take `Z=R/t, F=tE`. Then `x′≥x/t` and `y′=ty`, and `(H−x/t)(H−ty)<(H−x)(H−y)`, contradicting (13). For instance if `W≥2H` then `cd>H²/2`, so x,y are both below H/2, and the wing having the smaller residue must be odd (at p≡1 mod 8). More generally every negative prime appearing anywhere in the five budgets, if below p, must be `>W/12` by (10). These conditions control the individual factors, not just the sign of their product. They are weakest near the desired price 1.

### Why a strict step cannot be assumed even above W=1

Call the row isolated if **even allowing increased W**, all the negative divisors just specified reduce mod p to R or E. In the case `(R,E)=1` this happens **iff**

* R,E are distinct negative primes;
* `m∈{1,R}, n∈{1,E}` (at most one nontrivial);
* C_k has only positive prime factors, or is E or E²; and C_l has only positive prime factors, or is R or R².

Indeed a negative prime of R or E is itself an option, below p and not the other endpoint by coprimality. If `m>1` then `E=mH−c>(m−1)H≥3(m−1)≥m`, so a prime factor f of m cannot be E. It cannot be positive since `fR` is then a new negative divisor of X_k. Hence f=R, and `R²|m` would allow `R³`. The intervals `4j(j−1)<p<4j²` for `j=R,E` are disjoint. Also `R∤C_k`: otherwise `p≡1 mod R`, impossible for a negative prime by reciprocity. Thus any negative prime of `C_k≤R` must be E, and neither a further positive factor nor a third E is possible. Reverse for C_l. Sufficiency follows by listing the negative divisors, including those of RE.

For completeness if `(R,E)>1`, isolation is equivalent up to interchange to the following, still for an actual row: R a negative prime, n=1, **both** C budgets having only positive prime factors, `E=R f` with f a positive-character prime, `m∈{1,R,f}`.

Indeed `R=E` is impossible since `2R≡±1 mod p` would have positive character. At least one of R,E must be prime by the same negative-factor test. Take it to be R. The only possible negative prime of E is then R, and it divides E to an odd exponent. A positive prime f of E forces `Rf=E`; if none exists, `R³` is an option, so E would equal it. But then `2R²≡±1 mod p` gives `p≤2R²+1<R³=E`, impossible. A negative prime of either C budget would be R, excluded as above since R divides both endpoints. Since `n<R`, no prime of n can be negative, and no positive prime of n is possible either by multiplying it into E. Similarly the only negative prime allowed in m is R, and any positive prime of m forces `Rf=E`; using `m<E` and testing `R f²` or `R³` when present leaves exactly the stated possibilities. Conversely just list the negative divisors of the five budgets (in particular RE is `R² f`). This classification concerns isolation, not sterility of the exits.

At `2094481`, a different initial allocation from the same full miss gives

    R=523631, E=1753519, H=1753555, m=n=1, k=43, l=4919595,
    c=36, d=1229924, W=101.

This is isolated, with all exit tests empty. **W itself**, however, is negative at p. Taking it as a new seed, outside these five divisor moves, gives `H′=39, K=259, W′=41` and the X triple `(523685,42771794452390,4235354806)`. Nothing proves that W always has this sign or that the change would always decrease it. The bottom at `1724209`, isolated in the *different* incidence sense of §3, is a further warning against a universal same-label rule.

**Replay.** `(ulimit -v 1000000; timeout 30 uv run --offline --no-project --with sympy python -m scripts.z89_obstruct_dual)` rechecks the full misses in the §8 sense, the strict contractions and the isolated example; audits raw vs reduced X and Y costs for all negative divisor choices on the initial 24,8,36 oriented rows respectively. Exact Fraction checks of the exits. Single-lane EVIDENCE, not an independent review. F1–4 as in §§5–6: p fixed prime 1 mod 24; F1 has no negative seed and the ceiling identities use numerator 4 specifically, no transfer to 8. No new census or conclusions at composites.

**Gap (B1–6).** This descent preserves both reductions for the chosen Z, not merely quadratic signs. But (12)–(13) can be vacuous on proper signed divisors; W=1 itself gives a mixed pair, not necessarily a payment. A disproof would require excluding *every* triple, not exhibiting a closed row. No such obstruction or global forced exit is obtained. A next target is the transverse step at an isolated row: use the sign at W, its individual factors, or the real budgets at the interchanged labels, rather than more moves at the same five budgets.

## 11. R2b: global projection onto the negative seeds

Fix a prime `p≡1 (24)`; χ is the Legendre symbol mod p. Consider **every** `1≤R<p, χ(R)=−1` at once. These are precisely the available oriented seeds if the §7 marks have no cost restriction (CRT at the end of §7). For each R keep the **canonical** k,H of §9 and test all three completions of §6. A triple is *visible* if one such test produces that triple up to permutation. No graph moves, choice of start, or strict ranking is required. This is different from `Z62_INVERSE.md` §§2–3 (small-slice structure at zeros of the star line) and `Z62_INVERSEF.md` §§2–3 (its subproduct criterion and the full two-type parametrization). We use the latter parametrization in the notation of `notes/z84/GEOM_LATTICE.md` Thms 1,3. No priority claim.

**Global alternative (PROVED relative to those elementary parametrizations and reciprocity).** Every Type II solution is visible. If all the negative-seed tests miss, then either ES fails or **every** solution is Type I of the following restricted shape. In fact the restrictions hold for any invisible triple separately. Write

    x=e b d,  y=e t d,  z=p e b t,    b≤t,   (b,t)=1,
    k=4x−p,   H=(4ebt−1)/p,    b+t=dH,    kH=4eb²+1.

Here k,H are the actual levels of this putative triple, *not* asserted to be the canonical pair of any one seed. Put `ρ` equal to the least prime of negative character dividing eb. Then

* `χ(e)=χ(b)=−1, χ(d)=χ(t)=+1`, `x<p<y`, and `X_k=x, Y_H=ebt` have **no negative divisor** in `(k/4,p)` and `(H/4,p)` respectively.
* `k>4ebd/ρ, H>4eb/ρ`, and `ρ²>4ed`. In particular e contains **exactly one** negative prime occurrence, and its remaining factor is `<ρ/(4d)`. Every prime factor of d is positive in character.
* `k>2√(pd)`, `b³>p+k`, `4d<ρ≤min(e,b)` and `k<eb`. Thus `d³<x/16`, and even one solution in a smallest-denominator window `k≤2√p` would force a canonical hit.
* Every positive-character divisor u of t satisfies `u<ρ²/(4ed)` or `u>2ρd`. Since `ρ²/(4ed)≤ρ/(4d)<2ρd`, this is a true divisor gap for t, not an assertion that the corresponding residues fail to generate a group.

**Visibility principle.** At a level j≡3 mod 4, every negative divisor `R<p` of `X_j` with `4R>j` gives the canonical X label j, because `j≡−p mod 4R`. Likewise for `R|Y_j,4R>j`, by `j≡−1/p mod 4R`. Conversely those conditions are necessary to generate that label. All splittings after its first denominator are tested: if `a/L` is the reduced remainder, a split gives `(a y−L)(a z−L)=L²` with positive factors, the first congruent to `−L mod a`. Dividing that factor by L and cancelling gives a ratio of two divisors of L opposite mod a, and the decoder of §1 reproduces the split. In particular this is a projection statement for actual triples, not just for signs.

**Type II.** Write the denominators as `x=e b t, p e b f, p e t f` with `b≤t`, `j=4x−p`, `jf=b+t`. The smallest denominator must be x and `x≤3p/4`. On divisors u of X_j or Y_j the transfer `χ(u)=(u/j)` holds by the reciprocity argument of §1 (for Y use `p j≡−1` at each odd prime factor; the same supplement at 2). Thus `χ(bt)=−1` from `b≡−t mod j` and `j≡3 mod 4`. If t is negative, take R=t; if t is positive and e negative, take R=et; otherwise take R=x. In all cases `R≥t≥j/2` and X captures the triple.

**Type I.** Here x is smallest since `z≥p`, so `x≤3p/4`. We have χ(e)=−1 by `GEOM_LATTICE` Thm 3(b); `χ(bt)=−1` follows as above on Y_H. Suppose first that b is positive in character. Then eb is negative; if `k<4eb`, X sees the triple. Otherwise `H=(4eb²+1)/k≤b` by integrality, so `t=(pH+1)/(4eb)<p` and `4t>H`; t is negative and Y sees it. Thus invisibility requires b negative and t positive. Also d is positive in character, or else x itself works at X. This proves the signs and the two divisor exclusions by visibility.

Put `L=max(e,b)`. Both ed and bd are negative divisors of x, so `k>4Ld`; both et and bt are negative divisors of Y_H at least `t≥H/2`, so both must exceed p (no factor p occurs). Thus `y>p` and `H>4L`. Now `x/ρ` is negative, giving `k>4ebd/ρ`. Also `ρt` is negative, so `ρt>p`, whence `H=(4ebt−1)/p>4eb/ρ` (multiply by pρ and use `4eb>ρ`). These strict rational bounds with integral k,H require a little care when multiplying. Since `ρ|eb`, each bound is an integer; `kH=4eb²+1` therefore gives `4eb²>16e²b²d/ρ²`, as claimed. Each of e,b is at least ρ. It follows that `ρ>4d`, that a negative prime of e leaves a cofactor `<ρ/(4d)` (all its prime factors are positive by minimality of ρ), and `b²>4ed`. If d had a negative prime factor f then `x/f` would be a negative divisor at least eb, impossible since `k=(4eb²+1)/H<eb`. Finally `k>4Ld≥4√(xd)>2√(pd)`, and `b³>4ebd=p+k`.

For the last bullet, if `u|t, χ(u)=1, u≤2ρd`, then `ρt/u≥t/(2d)≥H/4`, with equality impossible. It is a negative divisor of Y_H and must exceed p. Hence `H>4ebu/ρ` since `pρH=4ebρt−ρ≥4ebup+4eb−ρ`. Multiplication gives `ρ²>4edu`.

**Why this is not ES.** The conclusion under simultaneous failure concerns *all* triples rather than arrangements in individual failed slices. It does not show that there must be any triple; the inverse alternative includes the empty set. Nor can an arbitrary Type I solution be put at a canonical seed without further work.

**A genuine hidden triple, but no prime failure.** At `p=200041` (121 mod 840) take `(e,b,t,d)=(71,719,34616,1)`. This gives `(51049,2457736,353494888399544)` and `(k,H)=(4155,35335)`. The only negative divisors of x are 71,719; the negative divisors of ebt below p are all ≤5752, below H/4. The other p-free denominator is >p, beyond any canonical X (see §10); getting z via C instead of Y would require the label `pH`, divisible by p and therefore impossible at a canonical X/C row. Thus this triple is invisible. But at the **same prime**, seed 23 sees Type II `(50025,6671367350,174035670)` and seed 11 sees Type I `(310127163038,7751590,50335)`. `(ulimit -v 1000000; timeout 12 uv run --offline --no-project python -m scripts.z89_obstruct_projection)` checks primality by trial division, exact fractions and the two visibility windows of bullet 1 (the Opus review also checked the other bounds), and independently tests possible first denominators of the three triples directly at every negative seed (single-lane EVIDENCE).

**Disproof requirement and remaining gap.** After a hypothetical failure on all signed rows one would still have to exclude the following finite arithmetic test. Search `e,b,d` only in the bounds above (in particular `ebd<p`, `b³>p+k`, `16d³<ebd`, and the asserted prime factor restrictions), requiring

    k=4ebd−p > 2√(pd),    k | 4eb²+1,    t=d(4eb²+1)/k−b ≥ b

and the two negative-divisor exclusions on `X_k,Y_H` and the positive-character divisor gap on t. This is necessary by the projection and sufficient for **a hit** because `4ebt=pH+1` and `b+t=dH` follow by multiplication. No all-row failure at an actual prime was found. Conversely I do not know how to force a triple with small k, or any of these large-k splits, from the signed supplies of §7. The unsigned level minima of §10 alone cannot stand for this all-seed hypothesis.

**Screens.** F1: the nontrivial signs here are transferred from actual witnesses of a prime, not produced at squares. F2: the defining residue intervals are mod 4R, not 8R, and the proof uses the numerator-4 sign law for the type parameters. F3: no composite implication. F4: neither projection nor tail test restricts to a star line; see §§5–6 for those controls. B1–6: the p-dependent seed set is exhaustive only as stated, no averaging, no estimate of the number of winners or inference from a sign to a solution. The exact residual tied divisibility is displayed above. Assessment: the combined approach has not produced a global obstruction or an unconditional positive solution for arbitrary p.
