# Hostile cross-lab review — z132 ISLAND at `0cb4014ca`

Reviewer: Claude Opus (side agent z132-risland), reviewing Astra work. Independent of the author lane.
Objects: `notes/z132/ISLAND.md` at `0cb4014ca` (whole note, §§0–4); context PUSH at `1a8d3708c` (§§1, 5–6),
LAST at `036f59453` (§8 graph definition), SHOULDER at `0cb4014ca` (§§2–3). SMALL §1 not re-read.
The diff `471e59584..0cb4014ca` contains **no ISLAND script or data**: only `notes/z132/ISLAND.md` is new for this
lane (other files there are other lanes' notes/reviews). So the note rests on hand proof only.

**Verdict: ACCEPT-WITH-FIXES (minor: wording, scope pins, link hygiene; no mathematical error found).**
Triage BARRIER-SCOPED agreed (could equally be METHOD-CX); STATUS delta none agreed. No CLAIMED proof of ES.

## 1. What I checked by hand, line by line

**Setup (§1).** `d≡2 mod 4` (from `5p+1≡6 mod 8`, m odd); `G∈ℤ` (`m+y²≡11+9`); `(y,5G)=1` (a common prime of y,G
divides `20G−y²=m`); `k=(1+dy²)/5=4x−p=(py²+4G)/m`; `5 | 1+dy²` since `d≡1, y²≡4 mod 5`; `k≡3 mod 4`; `0<k<p`.
Lift identity (1): derived `kc=v+αaz²` from `k|T+4Fa²z²`, `Fav=x`, `4x≡p`; then
`1/(pFac)+αz²/(pFvc)=(v+αaz²)/(pFav c)=k/(px)=4/p−1/x`. ✓. The exhibited lift `T=p,F=G,a=d,v=1,z=y,c=5` has
`a=(dy,d)=d`, triple `(Gd, 5px, 5pG/y²)`. ✓. Consistent with LAST §8 (10) under `b↔v, h↔z, (h,b)=1↔(z,v)=1`. ✓
Inequalities (4): all four verified, including `d>5p/m≥50000m⁴U⁴/A` from (2). ✓

**§2, same direct x (z≤U, both types).** Congruences `I: k|Av−4Gaz²`, `II: k|v+az²` ✓ (`pA≡−4G mod k`). Equality in I
gives `Ad=4Fa²z²`, impossible mod 4 ✓. Alternatives: I `Av≥k` or `4Gaz²>k`; II `v≥k/2` or `az²≥k/2` ✓.
* First alternatives: I `1+4Fa²z²≤1+16C²A²U²≤1+4m²U²<k` (k≥10⁴m⁴U⁴) — positive and `<k`, so impossible ✓.
  II `k|FAa²z²−G` (multiply `p+4Fa²z²` by A) with both terms `<k` ⇒ equality ⇒ `A|G`, impossible ✓.
* Second alternatives: `Fv²=x²/(Fa²)≤16C²G²U⁴` ✓. Multiplying by `FvA` and `xA≡−G`:
  `I: k|Fv²A²+4G²z²`, `II: k|Fv²A−Gz²` ✓ (I checked the algebra term by term). Dividends `≤m⁴U⁴/12<k` ✓. I is
  positive ⇒ impossible; II ⇒ `Fv²A=Gz²` ⇒ `y|z` (as `(A,G)=1`), `Fa²z²=Gd²A` ⇒ `kFac=x+Fa²z²=Gd(1+dA)=5kx` ⇒
  `Fac=5x`, triple unchanged ✓. Minimality y follows since every `z<y≤U` is covered ✓.
* Two-unit criterion (`h/N=1/A+1/B` with `(h,N)=1` ⟺ coprime `r,t`, `rt|N`, `h|r+t`): re-derived both directions ✓.
  `(k,px)=1` (`(k,x)|p`, `p∤x`, `k<p`) ✓. Either `rt|x,k|r+t` or `p|r`: `rt|x,k|pr+t` ✓. Lift `F=x/(rt), u=r`:
  `4Fu²≡pr/t mod k`, so II ⟺ `k|r+t`, I ⟺ `k|pr+t`; `a=(r,rt)=r`, debt 1 ✓. Hence x in no ES solution ✓
  (repeated denominators included; only z=1≤U is used).

**§2, same second denominator 5px (any level).** `n=20Gd−1=5p+dA`, `p∤n` ✓. `nv=4x′c−v=pc+(k′c−v)` gives I:
`nv=p(c+az²)` (impossible, `0<v<p`, `p∤n`) and II: `nv=pc+az²` ✓. (5) via `5p≡−dA mod n` ✓. (6) both identities
re-derived ✓. `i=0` ⇒ `wt²z²=Gd²A` and `(p+4wt²z²)/n=k` (checked: reduces to `5p=n−dA`) ⇒ same x ⇒ same triple ✓.
`j=0` ⇒ `wt²z²=Ad/20`, impossible ✓. Sign cases are exhaustive (`i<0⇒j>0`; `j<0⇒i>0`):
* `i<0`: `5tz²≥n|i|` ⇒ `wr|i|≤25Gdz²/n≤2U²`; and `d≤wr|i|` since `25Gz²−wrj` is a nonzero integer ✓.
* `i,j>0`: `r>20Gi/A`, `wrj<25GU²` ⇒ `wij<(5/4)AU²` ⇒ `d≤wri<25GU²·i≤50GAU⁴` ✓.
* `j<0`: `Ar=n|j|+100Gtz²` ⇒ `wt|j|≤5GdA/n<A`; identity `5Gd(A−4wt|j|)=(100Gtz²−|j|)wt` ✓; left factor odd ⇒
  `5Gd≤100GA²U²+A` ⇒ `d≤21A²U²` ✓.
All three contradict `d>50000m⁴U⁴/A>100GA²U⁴` ✓. The z=1 special case (`r=5r₀, t=Adr₀, G=Awr₀²`) ✓. ES exclusion
of 5px: `n/(5px)` reduced (`n=4·5x−1`, `p∤n`), `rt|5x` alone gives `r+t≤5x+1<n`, so `p|r`, `rt|5x`, `n|pr+t` ⇒ (5)
at z=1 with `w=5x/(rt)` ✓. Unconditional on debt apart from z=1.

**§3, rational slot.** `5pG/y²` nonintegral, only the third slot ✓; remaining pair sums to `m/(5pG)`, reduced
(`m≡1 mod 5`, `m|5p+1`, `(m,G)=1` as above) ✓. `rt|5G` impossible (`m>10G`) ✓. With `p` on r: `m|r−5t`. `r>5t`:
`0<r−5t<m` ✓. `r<5t`: `5t−r=im>10G` ⇒ `t>2G`, `t∈{5G,5G/2}` ⇒ `5|t`, `r≤2`, `i≤2`; `−r≡i mod 5` impossible ✓.
`r=5t` ⇒ `(r,t)=(5,1)` ⇒ pair `(5pG·md/(5pm), 5pG·md/m)=(x,5px)` ✓. No debt cutoff ✓. Closing role cases
(x not second slot since `<p`; 5px not direct; integral third slot ⇒ integral ES solution) ✓. Coverage of all
(slot, slot) role pairs: complete.

**§4 applicability.** PUSH (7): `y=3a`, `a≡1 mod 5`, odd ⇒ `y²≡9 mod 20`; m prime ⇒ `(y,m)=1`; `y<√m=U`; (2) at
`U=√m`: `m⁷≤p^.868≪9p/10⁴` ✓. §5.2 ranges `p^.051..p^.057<√m` (`m>Y^.119`) ✓; §5.3 `m=p^{o(1)}` ✓.
SHOULDER: `H≡3 mod 10` ⇒ `H²≡9 mod 20`, `(H,m)=1` imposed, `H²<289X²<m`, (2) at `U=H`: `m⁵H²≤p^{.88+o(1)}` ✓.
F1 screen: `(m/p)=(p/m)=(−1/m)(5/m)=−1` ✓.

## 2. Independent replay (`uv`, sympy, `ulimit -v 1e6`, `timeout 90`, one process, `mktemp -d` scratch)

Independent of the note's lemma: ES splits found by enumerating all `δ|N²`, `δ≡−N mod h` for
`(hA−N)(hB−N)=N²`; same-level lifts by brute force over `F|x`, `a|x/F`, `z≤U`, both T; second-slot lifts by all
ordered `w·t·r=5x`, `z≤U`, both types, then checking `0<k′<p`, `k′≡3 mod 4`, `k′|T+4wu²`, `(u,x′/w)=t`.
* **10 instances satisfying (2)** — `(m,y,U)=(11,3,3)` p≈1.45·10¹⁰ (×2), `(31,3,3)` p≈2.58·10¹² (×2), `(71,7,7)`
  p≈8.84·10¹⁴ (×2), `(71,3,7)` p≈4.81·10¹⁵ (×2), `(191,13,13)` p≈4.30·10¹⁷ (×2): all pass: x and 5px in no ES
  solution; rational slot's only completing pair is `(x,5px)`; min debt at k is exactly y; every z≤U lift sharing
  a denominator at k gives the same triple; every second-slot-5px lift (1–2 merged copies) has `x′=x`.
* **36 sub-threshold instances** (p≈10⁴,10⁶,10⁸, (2) false): the ES-sterility of x, 5px and rational-slot rigidity
  still hold in all; **falsifier hit** at `p=15137, m=71, y=7, U=7`: min debt is 4, and the vertex shares x=6396
  with `(6396, 74139/8, 61349231684)`. So the size hypothesis is not vacuous for the same-x part; consistent with
  the note (no claim below (2)).

## 3. Critique and required fixes (by location)

1. **§4, PUSH paragraph, "need not use a single common-denominator move".** Isolation says such a chain
   *cannot* contain one (no edge at any of these vertices in the bound-U graph). Write "uses no / cannot use".
2. **§4, SHOULDER paragraph; §0 Label.** Pin U: isolation there is in the graph with `U=H`; the incoming
   `(1,W)` vertex has debt `W≫H p^.025>U`, so it is not a vertex of that graph, and (2) cannot be pushed to U≈W
   (`m⁵W⁴` exceeds p). Also state that the *vertex* isolation is pointwise-PROVED for any admissible `(m,H)`, while
   "entry to the conditional chain" inherits SHOULDER's CONDITIONAL label (THREE stack/GRH); §0's "§4 applications
   relative to the indicated supply results" should name that this includes a CONDITIONAL one, not only BV.
3. **§0 Result, "arbitrarily many".** Replace by the actual count `(log p)^{log 2−o(1)}` on the PUSH §5.2/5.3
   populations (positive-proportion / density-one), to avoid reading it as "for every p".
4. **Priority/overlap (§2).** The sterility of x is already stated in PUSH §5.1 ("Each such x is sterile by the
   debt-one test"); cite it. The genuinely new content is the 5px and rational-slot rigidity and the arbitrary-level
   second-slot analysis.
5. **Link hygiene.** At `0cb4014ca` the tree contains **neither** `notes/z132/LAST.md` nor `notes/z132/PUSH.md`
   (they live at `036f59453`, `1a8d3708c`); the relative links are dead until those branches are merged. Export
   must land them together or link by commit.
6. **No artifact.** Add a small replay script (e.g. the check in §2 above) to `scripts/` so the theorem has a
   replayable sanity certificate; optional but cheap.
7. **Form (optional).** §2 "v≥k/(2A)" can be `v≥k/A` (the weaker bound is harmless); in §2 state explicitly that
   the case split `i<0`, `i,j>0`, `j<0`, `i=0`, `j=0` is exhaustive; §1 should restate `p≡1 mod 8` in the theorem
   hypotheses (it is used for `d≡2 mod 4`).
8. **Review line** to be updated to cite this file.

## 4. Scope / labels / triage

Label "§§1–3 PROVED elementary" is justified: all steps verified, no exceptional primes under (2). Scope sentence is
accurate (retention of one denominator; no trap, no supply, no ES counterexample). F1–F4 screens adequate.
Triage BARRIER-SCOPED (FRONTIER §6, one line; merge with LAST §8's line — same root cause: two-unit-split rigidity
at a retained denominator). STATUS delta: none.

## 5. Not checked

SMALL §1 static argument (cited, not re-read); PUSH §§2–3, §5 supply/BV estimates and SHOULDER's conditional supply
(taken as given; ISLAND only consumes their pointwise hypotheses, which I checked); LAST §§9–10. Replay is finite
sanity only (46 primes, smallest admissible (m,y)), not a certificate of the asymptotic statements.
