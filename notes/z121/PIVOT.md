# PIVOT — signed changes of both levels at a determinant defect

## §0

Result: At every sufficiently large hard prime, `Θ(log log p)` consecutive opposite-diagonal drops can be forced through the dyadic stall (all signs relative to Lean-checked Dirichlet GRH, unrefereed; unconditionally only the final sign imposed with last defect `≪p^.49995`; matching order for §7's rule, not payment); separately, signed two-atom pivots miss all positive defect-five starts at 2521 (finite, §5) and handle only `O(p^.489)` launches (2), a fraction `≪p^(−.00088)` of the z120 `UNWIND` §12 supply per prescribed `(t,v)` at each large prime (§4).
Label: PROVED (algebra, §4 relative to z79 `ANALYTIC_PUSH` §2; supply comparison relative to z120 `UNWIND` §12; §7 all-sign supply relative to Lean-checked Dirichlet GRH, unrefereed, and named inputs there, final-sign variant relative to UNWIND §12.2, order upper bound elementary); CERTIFIED (§5 two-atom checks at six primes, the 33-label detour at 2521, and the §7 example, each two engines); EVIDENCE (§6 frequencies, reviewer engine).
Scope: §§1–5 have full Type II as the terminal with unrestricted signed partner and row or column ties. §6 gives both types a negative launch below defect `8q` (least nonresidue `q`); it need not be active or reach five (exactly the classical 3 or 15 windows, no new coverage). §7 changes the determinant at every step and has no guarantee at the last site. No exclusion of general Type I escapes or many-factor products, no proof/disproof of ES.
Review: Cross-model (Opus) [REVIEW_PIVOT_OPUS](../../data/z121/xreview/REVIEW_PIVOT_OPUS.md), ACCEPT-WITH-FIXES on `c6abecfe6` (§§1–5 before the Type I detour; z79 and z120 inputs taken as cited, independent finite replay). Supplement S1–3 on `e1b87220d` in the same report: ACCEPT-WITH-FIXES on the §5 detour and §6, including a direct two-term replay of the former. Scope and form fixes incorporated. §7: Opus [REVIEW_PIVOT_OPUS2](../../data/z121/xreview/REVIEW_PIVOT_OPUS2.md), ACCEPT-WITH-FIXES on `36dc5f186`, `51f0a3fb9` (F1–5 incorporated; §7 activation and UNWIND twist taken as cited).
Triage: BARRIER-SCOPED / METHOD-CX (§§1–6); §7 scoped positive construction (WAVES only), BARRIER-SCOPED for the order upper bound under (7)'s site hypotheses.
STATUS delta: none

|Screen|Check|
|---|---|
|F1 odd squares|At a terminal, `a=4gjD−1` below divides `gp+j`; reciprocity gives `(gj/a)=+1` and `(p/a)=−1` (Jacobi), impossible for squares. The §6 negative sign is unavailable too. No mixed solutions excluded.|
|F2 C-even / numerator 8|Both parities of `D` below are allowed. The decoder at eight needs even `D` (`EISEN` §6); the pivot does not force that. The §2 triangular example has `D=11`. At 241 neither `(p+15)/4=64` nor `(15p+1)/4=904=8·113` has a prime factor outside `H` of §6 (`113≡8 mod 15`); no shift-15 pay. No implication at `8/131,8/241`.|
|F3 composite zeros|No blanket positive implication, in particular none at 4545. The pivot algebra is valid with an odd composite too; the cited large-prime supply is not.|
|F4 restricted zeros|Both levels vary freely, including at the 14 star zeros. §5 checks 409,577,5569,3361. At 2521 the obstruction holds even allowing all ten ordered terminals, not just a López line.|

**Screening.** The input `p` stays fixed. No inference of occurrence from a sign or from the number of near misses, no fixed-menu universality. The sought step uses an *actual* second factorization at another shift, not reflection preserving a squareclass. B2 remains in producing it with the required matching. Nothing uses BM sufficiency, near-square identities, averaging in `p`, or a logical or asymptotic disproof.

## 1. Pivot rule and terminal

Write `[A,t;v,B]` for the matrix with rows `(A,2t),(2pv,B)`. A **row atom** has `A=4st−1, B=4uv−1`; all letters integral. A **column atom** interchanges `t,v` in these two ties. Zero and negative letters are allowed in either. A positive row atom has `s,t,u,v>0`. Put

    d=4su−p,   G=dtv−st−uv,   r=det M=1+4G.

Thus `r=4vw−A` with `w=A u−pt` as in [UNWIND §12](../z120/UNWIND.md). The launch need not be an accessible prefix. A **terminal** is a positive row atom `W=[a,T;V,b]` of determinant one. It is automatically also a column atom: e.g. `a+1` is divisible by `4V` since `ab=4pTV+1` and `b≡−1 mod 4V`. Write

    X=(a+1)/(4V),  Y=(b+1)/(4T),  g=gcd(T,V),  T=g i, V=g l,
    X=i j,  Y=l k,  D=i l,  e=4XY−p=X/T+Y/V=(j+k)/g.

Here all letters are positive integers by both ties. This gives `p=4Djk−(j+k)/g`, hence denominators `Djk,pgDj,pgDk`. Conversely every Type II tuple gives these terminals for all coprime splits `D=i l`; this is [EISEN §6](../z114/EISEN.md), swapping the off-diagonal convention if needed.

**Rule.** From a positive row atom `M` with `r>1`, take any signed row or column atom `N` of the same determinant. Ask whether the **net** change of rows or columns, up to sign, is a terminal:

    M=−W N   or   M=−N W.                                           (1)

We also test (1) with `W` replaced by `W⁻¹`. The minus sign is necessary on the diagonals modulo four. In (1) itself keeping both atoms positive cannot work. There is no restriction on intermediate changes, word lengths or letter sizes, only on the stated net comparison. Also (1) covers scalar-normalized binary products `M N` or `N M` paying up to sign: rearranging gives (1) with the adjugate partner, which exchanges row and column ties. Even if the two determinants were initially unspecified in such a product, its equation `M=c W adj(N)` or its right analogue forces `c=±1`: `W⁻¹ M` is integral and `adj(N)` primitive (use the odd diagonal tied to the top-right slot), so `c` is integral; primitivity of `M` then forces the unit. Flipping both off-diagonal signs of `W⁻¹` gives another terminal. No claim for a word of three or more independent atoms whose complementary product is not an atom.

## 2. A positive transfer and why it is narrow (PROVED)

At `G>0` and a positive launch put

    x=dt−u=(st+G)/v,   y=dv−s=(uv+G)/t.

They are positive, and `xy=su+Gd=(p+rd)/4`. If a **second** positive factorization `US=xy` has `rd | x+U, y+S`, take `T=(x+U)/(rd), V=(y+S)/(rd)`. Then `xV=ST, yT=UV`, and `rd=x/T+y/V`, giving the terminal `[4ST−1,T;V,4UV−1]`. It realizes (1) on the left with the row partner at the **same** `s,u` and `τ=t−rT, ν=v−rV`: `dτ−u=−U, dν−s=−S`, hence determinant `r`; direct multiplication gives `M=−WN`. Conversely, at unchanged `s,u` in this left row pivot one gets `t−τ=rT, v−ν=rV` by taking the off-diagonals of `M adj(N)`. The terminal then has `X=x,Y=y` (use `τ=TB−bt, ν=VA−av`), hence this second factorization. It can be a new split, not merely a reversal on `(p+d)/4`.

**An adjacent-factor step.** Suppose `v>1`, `r|t+1,v−1`, and `|s−u−d−G|<r`. Then `G=dtv−st−uv≡s−u−d mod r`, so equality holds. Thus `(s−d)(u+d)=su+Gd` with `s−d=u+G>0`. Take `S=s−d,U=u+d`; the two required sums are `d(t+1),d(v−1)`. This contracts to one with `τ=−1,ν=1`, simultaneously exposing the split `(4s+1)(4u−1)=4p−r` of the opposite offset. No assumption on old or new character is needed at the extraction.

For instance at the hard prime `272329`, `(s,u,t,v)=(267,255,29,121)` has `d=11,G=1,r=5` and `(A/p)=−1`. This uses a genuine refactorization `64·1064=256·266` at the new integer, moving `(29,121)` to `(6,24)`: `[30971,29;121,123419]=−[6143,6;24,25535][−1069,−1;1,1019]`. The script in §5 checks this example; no claim of the original compulsory prefix here.

**A triangular step.** If `s|G` and `r|v`, this works without any new divisor hypothesis. Put `S=s, U=u+(G/s)d`, so `US=xy`. Then `V=v/r, T=(t+G/s)/r` are integers since `r|vx=st+G` and `(s,r)=1`. This is a triangular partner `τ=−G/s, ν=0`. Both levels can change and the shift multiplies by `r`.

Example: take large primes `p≡1 mod 840, p≡−1 mod 43` (Dirichlet), `s=1,t=54,v=5,A=215,u=(54p+11)/215`. Then `w=11`, `r=5`, `(A/p)=−1`, `0<2w<A` and `v` is least activating; for large enough `p` even (25) of UNWIND holds. The transfer gives `T=11,V=1`. This is not new coverage: the output is already available by `43|p+1`.

**Deep asymmetric case.** If `d>max(s,2x)` and `s<d/2`, any such second factorization has `U≥rd−x>x`, so `S<y`. More specifically `S=(su+Gd)/U < d` whenever `su+Gd<d(rd−x)`. Under this last inequality `rd|y+S=dv−s+S` forces `S=s`, then `r|v`. If also `(s,d)=1`, `U=u+Gd/s` forces `s|G`. All these hypotheses hold in UNWIND (27) at large `p`: `d≥u/t≫p/A`, `x=w≪A`, `s≪A`, `su+Gd≪p+rd`, `d²≫p`, and `s<p` at prime `p`. There `G=o(s)` and `r>v`, so **not one** of those starts can use the same-`s,u` left row transfer just proved. The obstruction below allows changing both.

## 3. Mismatches for arbitrary signed partners (PROVED)

Fix `η=1/100000, ρ=1/10000`, `1≤t,v≤p^η`. Consider all positive row launches with

    p^.49≤A≤2p^.49,   u=ceil(pt/A),    1<r≪v A p^(−ρ).               (2)

No condition on character, least activation or `v|s` is needed. Then `B≍p^.51 t v`; distinct launches have `B` separated by `≫p^.02` since `pt/A` changes by `≫p^.02` between successive admissible `A`'s. To handle the right option of (1), transpose in bracket coordinates (swap off-diagonal slots, an anti-involution). Thus write `M=[A,f;h,B]=−WN` with `(f,h)=(t,v)` or `(v,t)`; the original row ties of `M` are no longer needed. For the inverse orientation flip the signs of both off-diagonal slots throughout; this gives the same equation with `f,h` both negated. Put `N=[C,τ;ν,F]` and

    m=τ/T=B−bf/T,    n=ν/V=A−ah/V.

If `N` has column ties, `aτ+TF=−f` gives `|τ|≤|T−f|` since `F=4zτ−1` and `a+4zT` is odd. This costs `O(1)` launches per `W` by spacing. Otherwise `C=4cτ−1, F=4zν−1`. From `M adj(N)=−r W` obtain

    r=f/T+H m=h/V+K n,     H=A−4cf,    K=B−4zh.
    H≡−1 mod T/(T,f),      K≡−1 mod V/(V,h).                        (3)

Indeed `τ≡f mod T, ν≡h mod V`. Both multipliers are odd, so `|m|,|n|≤r+p^η=o(A)`. This excludes negative `f,h` here. Thus `X≍A/h, Y≍B/f` for the terminal letters of §1, and

    A m+(bf/T)n=r−fh/(TV).

Hence for `L≤|m|<2L, L≥1`, `|n|≍A L/B`. The `|m|<1` case costs `O(1)` as before. On this dyad at most `O(1+L p^(−.02))` launches per terminal pass by spacing. For large `L` use (3): `|H|≪ A/L, |K|≪ B/L`. **Fixing either multiplier** costs `p^o(1)` launches, by the divisor bound applied to

    B(A−H)=f[4ph+(1−Hb)/T],    A(B−K)=h[4pf+(1−Ka)/V].               (4)

On `|m|≥1` the two right sides, for the respective tests, are nonzero at any hit: indeed `H=o(A)` and `K=o(B)` from (3), `|n|≍A L/B` and `r+p^η=o(A)`. All letters are of polynomial size by §1 (`e≤j+k≤2jk`, hence `Djk≤p/2`, `g≤j+k`). Thus on the dyad another upper bound is

    p^o(1) (1+min(A f/T,B h/V)/L).

With `Z=max(T,p^(−.02)V)`, the minimum in the numerator is `≪p^(.49+3η)/Z`. Taking the better bound and summing dyads, the number of launches paying by a specified terminal is at most

    p^o(1) (1+p^(.235+2η)/√Z).                                      (5)

## 4. The incidence loss at every prescribed prime

**Theorem (PROVED rel. [z79 ANALYTIC_PUSH §2 (1)](../z79/ANALYTIC_PUSH.md), including z78 conductor enlargement, Weil, stationary phase and the second derivative test).** At a fixed sufficiently large prime `p≡1 mod 4`, for every prescribed `t,v` above, at most `O(p^.489)` launches (2) admit (1). In contrast [UNWIND §12.2](../z120/UNWIND.md) gives `≫p^(.49−ρ)/(tv)≥p^.48988` launches satisfying (2) **with** its signs, ordering and prefix tests (relative to its twisted and untwisted discrepancy bounds). The upper bound covers all of (2), not just the signed supply. Thus even reselecting both levels arbitrarily in a signed partner leaves a fraction `≪p^(−.00088)` of that supply per prescribed `(t,v)`. Not an exclusion of a single well-chosen start.

**Proof.** Count all terminals as in §1. Fixing `e` costs `p^o(1)` by `4Djk=p+e`. Fixing any two of `g,j,D` also costs `p^o(1)`: use the divisor factorizations of `4g²Dp+1`, `gp+j`, or `p+4j²D` in [Z57_BFII §1](../../Z57_BFII.md); the split of `D` costs only divisors. When `j≤k`, `gjD≤p/e`. Thus in dyadic boxes of these letters and `e` we have at most `p^o(1) min(e,(p/e)^(2/3))≤p^(.4+o(1))` terminals, and likewise swapping `j,k`. This handles the constant term of (5).

For the remaining term restrict to `X≍A/h, Y≍B/f` and also dyadically sort `T,V,g` (sizes and letters denoted the same). For the population `P` of a box,

    P ≤ p^o(1) min( TV/g,  p^(.49+2η)/T + p^(.51+2η)/V,
                    p^(13/41) g^(1+2/41) ).                        (6)

The first entry counts `g,i,l` and then factors `4g²Dp+1`. The second counts `e=X/T+Y/V`. For the third, at each `g` we need a positive word `4g·jkD−j−k=gp`, so apply the cited uniform z79 bound `R_M(n)≪n^(13/41+o(1)) M^(−11/41)` and sum over `g`; splits again cost divisors.

If `g≥p^.004`, multiplying the first two bounds gives `P²≤p^(.51+2η+o(1)) Z/g`, so `P/√Z≤p^(.253+η+o(1))`. If `g<p^.004` and `Z≤p^.154`, the first gives `P/√Z≤p^(.02+o(1))Z^(3/2)≤p^(.251+o(1))`. Otherwise the third gives exponent at most `13/41+.004(1+2/41)−.077+o(1)<.245`. Combining with (5) and summing boxes gives the claim, since `.235+.253+3η<.489`. All estimates are upper bounds with `p` fixed. ∎

## 5. Least nonterminal defect: an exact finite failure (CERTIFIED for the two-atom test)

At each hard prime `r=5` is attained by `s=t=v=1, u=(p+2)/3`. This is the least possible determinant above one, not necessarily an active negative start. At **2521** none of the 24 positive row atoms of determinant five pays by (1), even though twelve have `(A/p)=−1` and there are ten terminals, e.g. `[111,14;7,8903]`. The individual activated `r=5` example `[11,1;1,12219]` at 33601 in UNWIND §13 fails as well; other starts there do pay.

Replay (author engine; independent Opus direct level loop and Type II enumeration at all six primes in the review §1.2): `ulimit -v 500000; timeout 12 uv run --offline --no-project python -B scripts/z121_pivot.py`. At `G=0,1`, `0<d≤s+u+G` implies `s≤(p+G+1)/3` and `p/(4s)<u≤(p+G+s)/(4s−1)`. Factor `su+Gd` as §2, testing `d|x+u,y+s` to recover **every** `t,v`. For each `M,W`, the partner is now unique per side and orientation in (1), with both ties and zero slots tested directly. At 409,577,3361,5569 the terminal counts are `20,24,8,50` and pivotable determinant-five starts `12/20,22/28,8/28,16/50` respectively.

**Type I detour at the trap (CERTIFIED, author engine and Opus direct search in review S1).** At 2521 the 33 distinct labels `k∈{d,5d,A,B}` from those starts have no ES completion at **any** of the ordinary denominators `(p+k)/4` (thus neither lower nor upper shift of §2 works, even releasing the entire factorization and allowing Type I), or static denominators `p(1+k)/4`. But the dual denominator `p(1+pk)/4` works at `k=15,35`. In the replay all labels are `3 mod 4` and prime to `p`. The three residuals are `k/n` with `n=p(p+k)/4,p(1+k)/4,(1+pk)/4` respectively. The exact test is two divisor residues of `n` opposite mod `k`: by `(ky−n)(kz−n)=n²`, the smaller factor divided by `n` is a ratio of divisors, and conversely every ratio gives a factor and its complement.

## 6. Shift-three row: a negative launch at five is exactly the 3 or 15 window (PROVED)

Write `(P,C)=(p,1)` for II or `(1,p)` for I, `p` in a hard class, `q` its least positive nonresidue. Let `χ=(·/p)`. For `r≡5 mod 8` set

    m=(P+3C)/4,     n=(P+3Cr)/4.

A launch is a pair of positive factorizations `m=su, n=xy` with `3|x+u,y+s`, so `t=(x+u)/3, v=(y+s)/3`. The formulas reduce to §1 in II. Then

    3tv−st−uv=C(r−1)/4,    (4st−C)(4uv−C)−4Ptv=C² r.

Call it negative if `χ(sx)=−1`. This is the original sign `χ(A)` in II since `3A=p+4sx`; on I it is the product sign, **not** a diagonal test. At `r=1` the same equations are terminal on either sheet: `3=s/v+u/t`, and splitting `t,v` by their gcd gives the pair criterion below. No prefix requirement.

**Launch and sheet change.** Every hard prime has such a negative launch with `r<8q` on each sheet. Indeed for any prime nonresidue `ℓ≠2,3` take the least positive `r≡5 mod 8` with `3Cr≡−P mod ℓ`. Then `r<8ℓ`; `n` is even and divisible by `ℓ`. Use `s=1,u=m`, and `x=ℓ` or `2ℓ` chosen `−1 mod 3`. Both inventories are `1 mod 3`, and `χ(2)=+1`. If `m` has no negative prime factor, every negative launch in turn gives a negative prime `ℓ|n`. Thus one can restart on either sheet below `8ℓ`, a strict drop if `8ℓ≤r`; at the opposite sheet the new defect `r'` satisfies `9rr'≡1 mod ℓ`. No bound forcing a drop for a large private `ℓ`.

**At `r=5`, a negative launch exists iff there is a paying pair at 3 or 15 on this sheet.** A paying pair at `k` means opposite divisor residues in `L=(P+Ck)/4` modulo `k`. Cancel the common gcd of the divisors to write `L=Dab`, `a+b=gk`; then `P=4Dab−C(a+b)/g`. In II use §1. In I the denominators are `gDa,gDb,pDab` by substitution; `p∤Dab` and `g≤2L/k<p`.

For `z|m`, reciprocity gives `χ(z)=(z/3)`. So a negative divisor pays at 3, and one can use it for `u` and take `x=1` to launch negatively (`m≡1 mod 3`). With no such divisor, negative launch is exactly existence of a negative prime factor of `n` by the preceding construction with `r` kept at 5. At this defect, for `z|n`, `χ(z)=(z/15)`: at each odd prime factor `p` is congruent to `−15` or `−1/15`, and 2 has sign +. The kernel mod 15 is `H={1,2,4,8}`. If all prime factors are in `H`, no pair pays since `−1` is outside. Conversely take a prime factor outside. At residues `7,13,14`, multiply the factor by 2, pair with 2, or pair with 1 respectively. At residue `11`, its complement is `14` or `11` because `n≡4` or `1 mod 15` in the hard classes. In the latter case the complement is even, so **half the complement** is `13` and can be paired with 2. This also handles `2∥n`, extending the `4|n` argument of [z72 ROUND2](../../data/z72/counter_tail/ROUND2.md) and [z98 INDEX §12](../z98/INDEX.md). A pair at 15 requires a negative divisor since its ratio is `−1`; this proves both directions.

At **2521** the I launch `s=1,u=1891,x=29,y=326` pays at 15. The first hard prime missing a negative launch at five on both sheets is **3049**. Among 1005 hard primes below `4·10⁵`, 174 miss on both sheets, 421 on II and 358 on I (EVIDENCE, Opus engine, review S2–S3). One simple joint miss is **14281**. The respective `m` are `3571,10711`, primes `1 mod 3`; the `n` are `2·1787,2·26777`, both odd cofactors prime `2 mod 15` (trial division). This is not an ES failure: `1/3572+1/8054484+1/76517598` works (z72 ROUND2).

**Gap (Assessment).** The signed restart reaches an inventory with an actual negative factor, not necessarily one where its residue can be adjusted as at 15. Outside shift three there is no general way here to force a second split of `su+Gd` with the two required residues. The signed determinant test (1) imposes an additional restriction even with arbitrary partner levels. Other descents and ES remain open.

## 7. Iterating opposite-diagonal drops through the dyadic stall

**Theorem (PROVED rel. fixed-AP PNT for `b_i`, Bertrand for `v_i`, standard second derivative and Erdős–Turán bounds; all signs rel. Lean-checked Dirichlet GRH, unrefereed; final-sign-only variant rel. UNWIND §12.2's Burgess shift and Weil short twist; activation rel. [REM](REM.md) §4 at `b774e1d91`, hence UNWIND §9; [Opus review](../../data/z121/xreview/REVIEW_PIVOT_OPUS2.md)).** At every sufficiently large hard prime there is a chain of `J≫log log p` strict drops, each by the **first** row of REM (12) with a different diagonal and divisor product. At every site `χ(q)=−1`, all four exponents are positive, `v` is least activating, `p>16 max(w,r)²`, and no further decrease is possible at fixed `(q,z)` of REM (3). In particular the opposite prefix is compulsory given `(u,v)`. The defects fall from `p^(.5+o(1))` to `≪p^.4`. Without GRH one can still take the chain with only the final sign imposed and last defect `≪p^(.5−.00005)` (using UNWIND §12.2's short twist). This does **not** give a step after that, let alone `r=1`. The signs fail on squares; as before, prime-level activation is used and no even-multiplier or restricted-line terminal is promised. Dirichlet GRH status: [z84 LIT_SCOUT §2](../z84/LIT_SCOUT.md), unrefereed.

**The missing freedom.** In REM notation `q=4st−1, Q=4uv−1, w=qu−pt, r=4vw−q, z=sw`. Instead of taking `Q` alone, demand `vδ|q` and `δQ≡−1 mod 16t`. The reset is

    q'=δQ,    u'=q/(vδ),    t'=4t,    w'=4w−q/v=r/v.                 (7)

Indeed `q'u'=pt'+w'`. Also `z'=s'w'=r U/(4vt)` with `U=(q'+1)/4`, as required. The multiplier `δ` corrects the dyadic residue even when `u` is odd (so (13) fails). If the next `v'` is least then `r'<4w'=4r/v` (equality cannot occur). We force future divisibilities **before** choosing the initial site.

**Congruences.** Put `H=log p`, `E_i=100·20^i`. Let `J` be the largest even integer with `20^J≤H^(1/4)`, `t_i=4^(i+1)`, `L=4t_J≤H` for large `p`. In the signed version take distinct primes `h_i∈[H^10,2H^10]`, `h_i≡1 mod L, χ(h_i)=−1` for `0≤i≤J`. These exist by the standard GRH von Mangoldt sum bound: project to 1 mod L and weight by `(1−χ)/2`. The weighted main term is `H^10/(2φ(L))`, error `O(H^5 log²(pLH^10))` including prime powers; the twisted characters are nonprincipal since `p∤L`. In the other version use `h_i=1`.

For `i<J` take primes `v_i∈[H^(E_i),2H^(E_i)]` and distinct primes `b_i≤H` congruent to 5 mod 8. Start `q_0≡−1, u_0≡1 mod L`. Working modulo L (all denominators odd), at step i choose `δ_i=b_i^a`, `0≤a<t_{i+1}`, congruent to `(1−4u_i v_i)^(−1) mod 4t_{i+1}`. This works since 5 mod 8 generates the units 1 mod 4 at every dyadic precision, by successive squaring. Thus `δ_i≤H^(E_i/5)`. Iterate (7) modulo L; all `u_i` are odd, `q_i≡−1 mod 4t_i`.

Impose `h_0|u_0` and `v_i δ_i h_{i+1}|q_i` for all `i<J`. These are independent linear congruences on `q_0,u_0`: `q_1=δ_0(4u_0 v_0−1)`, and

    q_{i+2}=δ_{i+1}(4v_{i+1} q_i/(v_i δ_i)−1).

The rational affine coefficient of `q_0` (even i) or `u_0` (odd i) is a unit at the fresh odd primes being imposed. CRT leaves one progression per variable, each of modulus `p^o(1)` since `Σ E_i log H=o(log p)`, and all divisions now hold integrally by induction. In particular `h_i|u_i`.

**Simultaneous rounding.** The last error is

    w_J=4^J[(q_0−γ)u_0−pt_0−αq_0−β],

by expanding `w_{i+1}=4w_i−q_i/v_i`, with rational coefficients of absolute size at most `p^o(1)` by the affine recursions. For `√p≤q_0≤2√p` on its progression take the next `u_0` on its progression above `F(q_0)=(pt_0+αq_0+β)/(q_0−γ)`. We may require

    p^(−σ)/4^J < u_0−F(q_0) < 2p^(−σ)/4^J,                          (8)

with `σ=.1` in the signed version. Indeed the normalized rounding phase (residue minus F, divided by the `u_0` modulus), in progression-index coordinates, has second derivative of absolute size `p^(−.5+o(1))` and interval length `p^(.5+o(1))`. Through frequencies `p^.13` both normalized second derivative terms are `≤p^(−.185+o(1))`. Erdős–Turán gives discrepancy `O(p^(−.13))`, sufficient even after dividing the window by the modulus.

Without GRH use `σ=.00005` and restrict to `χ(q_J)=−1`. This is a fixed sign times a translated χ in the same index (J even and the slope is a unit mod p). Through frequencies `p^.001`, Taylor expansion on blocks of length `⌊p^.29⌋` has error `O(p^(.001+.87−1+o(1)))` by the third derivative bound. UNWIND §12.2 gives normalized twisted sums `≪p^(−.00015)` including frequency zero, the last incomplete block being negligible. The negative subsequence thus has density `1/2+o(1)` and discrepancy `O(p^(−.00015) log p)`, enough for (8).

**Signs, sizes and strictness.** Now `w_J≍p^(.5−σ)` and `u_0≍√p`. For `i≤J` both `q_i,u_i` lie between `√p H^(−E_i/4)` and `√p H^(E_i/4)` by (7): the next sizes cost at most `H^(2E_i)` either way. Backwards, `w_i=(q_i/v_i+w_{i+1})/4>0` and `w_i∼q_i/(4v_i)` for `i<J`, uniformly, since `q_i/v_i≥√p H^(−1.25E_i)/2` whereas `w_{i+1}≤√p H^(−10E_i)` by induction and (8).

Where needed choose `λ_i=h_i` (otherwise 1) to make `χ(λ_i q_i)=−1` in the signed version. Replace `(q_i,u_i,v_i)` by `(λ_i q_i,u_i/λ_i,λ_i v_i)`; at J change only the first two, then choose its `v_J=⌈q_J/(4w_J)⌉` using the changed diagonal. Every `w_i` and every earlier `Q_i` stays unchanged; (7) holds with `δ_i` replaced by `λ_{i+1}δ_i`, still a divisor as required. For `i<J` the changed defect `λ_i v_i w_{i+1}` is positive and `<4w_i` by the size separation, so those `v`'s too are least. All drops are strict by (7), with the asserted size and activation tests. Since `w_i` is odd and `t_i` dyadic, REM (3) is already at its floor; dividing an odd `u_i` by the chosen odd `λ_i` never repairs (13). Both levels increase, `q_i` increases (`q_{i+1}≥√p H^(.75E_i)` before scaling), and `z_i` decreases: before J it lies between `p H^(−2E_i)` and `p H^(−.25E_i)` after scaling; `z_J=p^(1−σ+o(1))`.

**Order upper bound (PROVED, elementary).** For any `J` consecutive transitions (7) on positive integer sites with `0<r_i<4w_i` and `p>16w_i²` throughout, put `X_i=√p/(4w_i)>1`. Since `q_i<4v_i w_i`,

    4v_{i+1} w_{i+1}>q_{i+1}≥4u_i v_i−1>pt_i/w_i.

Thus `w_{i+2}=r_{i+1}/v_{i+1}<16w_i w_{i+1}²/(pt_i)` and `X_{i+2}>t_i X_i X_{i+1}²` for `0≤i≤J−2`. Since `t_i=4^i t_0`, if `J≥3` then `X_3>4` and `4^(2^(J−3))<X_J≤√p/4`. Hence `J=O(log log p)`. This bounds only the length of this exact rule under these size conditions; it neither excludes earlier payment nor limits other resets.

**Small arithmetic instance (CERTIFIED, not the asymptotic parameters; author trial division and direct substitutions, independent Opus replay [§3 and Appendix A](../../data/z121/xreview/REVIEW_PIVOT_OPUS2.md)).** At prime `7905269689≡289 mod 840`, the rows `(q,u,t,v,w,r)` are

    382175    20685  1       5  20186  21545
    2068495   15287  4     121   4309  17061
    96185791   1315 16  170543    141    461

Here `δ=5,13`. Direct substitution, trial division through 88911 and Euler's criterion check (7), `p>16 max(w,r)²` and all three negative signs. Even at the initial even `w`, `t=1` gives the same fixed-product floor. The construction does not force fresh factors of the last diagonal: the CRT and rounding costs for an unbounded continuation all the way to a unit error are not controlled.
