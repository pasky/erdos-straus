# PIVOT — signed changes of both levels at a determinant defect

## §0

Result: An exact pivot to the new integer `(p+rd)/4` pays under a divisibility condition (§2), but the whole two-atom determinant-one pivot misses every positive defect-five start at 2521 and all but a power-saving fraction of the signed supply of `UNWIND` §12 at each large prime (§§3–5).
Label: PROVED (algebra, §4 relative to z79 `ANALYTIC_PUSH` §2; supply comparison relative to z120 `UNWIND` §12); EVIDENCE (exact finite checks with one engine, §5).
Scope: Full Type II as the terminal, unrestricted signed partner with row or column ties. Not arbitrary many-factor products, new defect supply, Type I escapes or a proof/disproof of ES.
Review: none
Triage: BARRIER-SCOPED / METHOD-CX
STATUS delta: none

|Screen|Check|
|---|---|
|F1 odd squares|At a terminal, `a=4gjD−1` below divides `gp+j`; reciprocity gives `(gj/a)=+1` and `(p/a)=−1` (Jacobi), impossible for squares. No mixed solutions excluded.|
|F2 C-even / numerator 8|Both parities of `D` below are allowed. The decoder at eight needs even `D` (`EISEN` §6); the pivot does not force that. The §2 triangular example has `D=11`. No implication at `8/131,8/241`.|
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

We also test (1) with `W` replaced by `W⁻¹`. The minus sign is necessary on the diagonals modulo four. In (1) itself keeping both atoms positive cannot work. There is no restriction on intermediate changes, word lengths or letter sizes, only on the stated net comparison. Also (1) covers scalar-normalized binary products `M N` or `N M` paying up to sign: rearranging gives (1) with the adjugate partner, which exchanges row and column ties. Even if the two determinants were initially unspecified in such a product, its equation `M=c W adj(N)` or its right analogue forces `c=±1` by primitivity of all the atoms (use the diagonal tied to the top-right slot) and unimodularity. Flipping both off-diagonal signs of `W⁻¹` gives another terminal. No claim for a word of three or more independent atoms whose complementary product is not an atom.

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

**Theorem (PROVED rel. [z79 ANALYTIC_PUSH §2 (1)](../z79/ANALYTIC_PUSH.md), including z78 conductor enlargement, Weil, stationary phase and the second derivative test).** At a fixed sufficiently large prime `p≡1 mod 4`, for every prescribed `t,v` above, at most `O(p^.489)` launches (2) admit (1). In contrast [UNWIND §12.2](../z120/UNWIND.md) gives `≫p^(.49−ρ)/(tv)≥p^.48988` launches satisfying (2) **with** its signs, ordering and prefix tests (relative to its twisted and untwisted discrepancy bounds). Thus even reselecting both levels arbitrarily in a signed partner leaves a power-saving fraction at most. Not an exclusion of a single well-chosen start.

**Proof.** Count all terminals as in §1. Fixing `e` costs `p^o(1)` by `4Djk=p+e`. Fixing any two of `g,j,D` also costs `p^o(1)`: use the divisor factorizations of `4g²Dp+1`, `gp+j`, or `p+4j²D` in [Z57_BFII §1](../../Z57_BFII.md); the split of `D` costs only divisors. When `j≤k`, `gjD≤p/e`. Thus in dyadic boxes of these letters and `e` we have at most `p^o(1) min(e,(p/e)^(2/3))≤p^(.4+o(1))` terminals, and likewise swapping `j,k`. This handles the constant term of (5).

For the remaining term restrict to `X≍A/h, Y≍B/f` and also dyadically sort `T,V,g` (sizes and letters denoted the same). For the population `P` of a box,

    P ≤ p^o(1) min( TV/g,  p^(.49+2η)/T + p^(.51+2η)/V,
                    p^(13/41) g^(1+2/41) ).                        (6)

The first entry counts `g,i,l` and then factors `4g²Dp+1`. The second counts `e=X/T+Y/V`. For the third, at each `g` we need a positive word `4g·jkD−j−k=gp`, so apply the cited uniform z79 bound `R_M(n)≪n^(13/41+o(1)) M^(−11/41)` and sum over `g`; splits again cost divisors.

If `g≥p^.004`, multiplying the first two bounds gives `P²≤p^(.51+2η+o(1)) Z/g`, so `P/√Z≤p^(.253+η+o(1))`. If `g<p^.004` and `Z≤p^.154`, the first gives `P/√Z≤p^(.02+o(1))Z^(3/2)≤p^(.251+o(1))`. Otherwise the third gives exponent at most `13/41+.004(1+2/41)−.077+o(1)<.245`. Combining with (5) and summing boxes gives the claim, since `.235+.253+3η<.489`. All estimates are upper bounds with `p` fixed. ∎

## 5. Least nonterminal defect: an exact finite failure

At each hard prime `r=5` is attained by `s=t=v=1, u=(p+2)/3`. This is the least possible determinant above one, not necessarily an active negative start. At **2521** none of the 24 positive row atoms of determinant five pays by (1), even though twelve have `(A/p)=−1` and there are ten terminals, e.g. `[111,14;7,8903]`. The individual activated `r=5` example `[11,1;1,12219]` at 33601 in UNWIND §13 fails as well; other starts there do pay.

Replay (one engine, EVIDENCE): `ulimit -v 500000; timeout 12 uv run --offline --no-project python -B scripts/z121_pivot.py`. At `G=0,1`, `0<d≤s+u+G` implies `s≤(p+G+1)/3` and `p/(4s)<u≤(p+G+s)/(4s−1)`. Factor `su+Gd` as §2, testing `d|x+u,y+s` to recover **every** `t,v`. For each `M,W`, the partner is now unique per side and orientation in (1), with both ties and zero slots tested directly. At 409,577,3361,5569 the terminal counts are `20,24,8,50` and pivotable determinant-five starts `12/20,22/28,8/28,16/50` respectively.

**Gap (Assessment).** No way found to force a new split of `su+Gd` with the two required residues. Nor does an arbitrary signed determinant partner guarantee the net change has a one-turn factorization: (4) makes that an additional restriction even after removing the old prefixes. A descent which changes the defect before this test or makes a Type I exit is not ruled out. ES remains open.
