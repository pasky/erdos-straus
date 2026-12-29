# REVIEW_HINGE_OPUSH — hostile cross-lab review of HINGE §6 (pointwise rigidity / ★ equivalence)

Reviewer: Claude Opus (side agent z132-rhingeh), independent of the Astra author. Target: `notes/z132/HINGE.md` at
`2931fa5f4` (diff `0565630e4..2931fa5f4`: only HINGE changed among note/scripts/data; §6 new, §0 Result/Label lines
extended). Scope as requested: **new §6 only**, plus the parts of §2 (lock) and §5 (uniqueness paragraph) on which §6
directly depends, plus the parent's proposed corollary. §§1, 3, 4, 5-supply not re-audited.

**Verdict: ACCEPT-WITH-FIXES** (fixes are clarity/precision; no mathematical gap found in §6).
**Triage:** agree NULL for STATUS, STATUS delta none. At most a one-line FRONTIER §6 merge into the existing
"retaining one denominator" barrier line (BARRIER-SCOPED): the no-release retained-pC payment at height ≤p^.06 *is* a
short ★ hit with a parity condition, so it is not a route around ★. No CLAIMED proof, nothing to alert.

## 1. Line-by-line check of §6

Conventions checked against EIGHTH §5 (8) and ISLAND (1): Type II with `F=G, u=dy, a=d, z=y, c=h`; `kh=v+dY`,
`n=4C−1`, `nv=hp+dY`, `nk=p+4Gd²Y`; `(y,v)=1` from `a=(u,x/F)`, `(y,h)=1` from `kh=v+dY`; unpaid ⟺ `Y∤G`.
All re-derived by hand.

**Rigidity (no minimality).** Hypotheses: `hv,y≤Z=p^.16`, unpaid, integral solution containing `pC` and a direct
`x′=(p+k′)/4`, `0<k′<p`, with `Gd|x′`.
* Third denominator `pCx′/R′`, `R′=n x′−pC=Ck′−x′>0`: ✓.
* `p∤R′`: `4R′=nk′−p`, `p|n ⟺ p|dY`, and `d<p`, `y<p`, `0<k′<p`: ✓. Hence `R′|Cx′`.
* `R′|C²`: `(k′,x′)|p` and `p∤k′`, so `(k′,x′)=1`, so `(R′,k′)=1`; with `C²k′=Cx′+CR′`: ✓.
* (16): `a=R′/(Gd)=hk′−w`, `a|h²Gd`; `k′=k−4Gdj` gives `a=dY−(4C−1)j=d(Y−4hGj)+j`: ✓.
* `j=0`: `dY|h²Gd ⇒ Y|G` (as `(y,h)=1`), contradiction with unpaid: ✓.
* (17): `h²G·d(Y−4hGj)≡−h²Gj` and `a|h²Gd` give `a|h²Gj`; `dY+j≡4Cj (mod a)` and `a|hC` give `a|h(dY+j)`: ✓.
* `j<0`: `(4C−1)|j|≤a≤hC ⇒ |j|<h/2`; from `a|h²G|j|`, `3hGd|j|≤h²G|j| ⇒ d<h` (note says `d≤h²`; true, weaker).
  `a≥3C≥p/(4Z)` vs `h|dY+j|≤Z⁵+Z²`; `Z⁵=p^.80=o(p^.84)` ⇒ `dY=−j` ⇒ `a=4CdY|hC ⇒ y|h`, contradiction: ✓.
* `j>0`: `j<v`. Positivity `d(Y−4hGj)+j>0` gives `4hGj<Y+j/d` (the note writes `4hG<Y+j/d`, which follows a
  fortiori; cleaner: `4hG<Y/j+1/d≤Y+1`). Then `a≤h²Gj=(hG)(hj)<(Z²/2)·Z` **using `hj<hv≤Z`** (not stated; needed
  for `Z³` rather than `Z⁴`). `d=x/(Gv)≥p/(2Z³)`; `Z⁶=p^.96=o(p)`; hence `Y=4hGj`, `a=j`, `h=1`, `k′=v`: ✓.
  Exactly the §1 equality row with `R′=dY/4`, unconditionally above an (effective, uncomputed) threshold.
* Side remark worth adding: since `p∤R′`, the third denominator is always divisible by p, so a retained-`pC`
  completion with a direct denominator is automatically Type II; "Type II" in item 1 is no restriction.

**1 ⇒ 2.** Debt-one Type II lift with second slot `pC`: credit `K′|x′` and `K′c′=C`; `Gd|K′` gives rigidity's
hypothesis; rigidity gives `h=1` so `K′=C=Gd`, `c′=1`. `A=j, B=w`: `k′=A+B`, `R′=CA|C² ⇒ A|C`, `C=At`,
`x′=CB`, `p=4ABt−A−B`; `k=4Cv−p=v+4CA<p ⇒ A<B`: ✓. Squarefree step: `ℓ²|G ⇒ ℓ|y` (as `Y=4GA`); replacing
`(G,d,y)→(G/ℓ²,dℓ²,y/ℓ)` keeps `x` and `4Fu²`, and the ISLAND gcd is `dℓ·gcd(y,ℓv)=dℓ²` (checked), so it is a genuine
lift of debt `y/ℓ<y` at the same level, contradicting minimality: ✓. Then `y²=4gA` with g squarefree gives
`y=2gb, A=gb²`; `y|C ⟺ 2|bt`: ✓. Bounds: `A+B=v≤p^.06`: ✓. Only minimality use is the squarefree step.

**2 ⇒ 1.** `(A,B)|p ⇒ 1`; v odd; `(2gb,v)=1`; `v≡3 (4)` from `p≡1 (4)`: ✓. `x=Cv`, `k=v+4A²t=v+dY` with
`dY=b²t·4g²b²=4A²t`: ✓. `k<p ⟺ 2v<4C(B−A)`, true as `C>p^.94/4`: ✓. ISLAND gcd `=b²t·gcd(2gb,v)=d`, debt y: ✓.
Old third denominator `pv/(4A)` nonintegral (pv odd): ✓. §2 hypotheses (`h=1`, g squarefree, `(g,v)=1`, `v≥3`,
`g,v,y≤p^.06`, `y<2A<v`): ✓. Paid lift `x′=ABt, F′=t, u′=A`: `p+4tA²=v(4At−1)`, `a′=gcd(A,AB)=A`, `V′=B`,
`c′=1`, slot `pAt=pC`, credit `C`, `y|C`; identity `1/(ABt)+1/(pAt)+1/(pBt)=4/p`: ✓.

**§2 lock (dependency), checked line by line:** `pY≡−4Gv² (k)`, `k≥dY≥p/(4Gv)`, `x/k≤Gv/Y`; Type I equality excluded
via `v|d ⇒ v|p`; all four size bounds (`16p^.60`, `p^.48`, `64p^.84` vs `k≥p^.88/4`) ✓; final `y|z` from
`YFV²=Gv²z²`, g squarefree ✓. §5's uniqueness paragraph (`F=Gb², bV=v, ab=d, b|(d,v)|p`) ✓. So "uniquely
minimizing by §2" in 2⇒1 is justified.

## 2. Required fixes (by location)

1. **§6 (15):** `A=gb², g squarefree` is a normalization (every A has one), not a condition. Say so, and state the
   condition intrinsically: **`bt` even ⟺ `2|t` or `4|A`** (b even ⟺ v₂(A)≥2), with A the **smaller** ★ variable
   (orientation matters: swapping roles of A,B changes the test). Then "one parity condition" is transparent.
2. **§6 Rigidity, j>0:** replace `4hG<Y+j/d` by `4hGj<Y+j/d` (⇒ `4hG≤Y`), and note `hj<hv≤Z` in `a≤h²Gj≪Z³`.
   In j<0, `d≤h²` can read `d<h` (cosmetic).
3. **§6 / §0 "no exceptional primes above an absolute threshold":** add that the threshold is effective but not
   computed, and that (15) is empty for `p<3^{1/.06}≈9·10⁷` (A+B≥3). The replay (§3) shows the statement genuinely
   fails at small p (rigidity violated with h=2 at p=1433; 2⇒1 minimality fails when §2 sizes are not met).
4. **§0 Result "this final move":** specify that §5's final arrow is the `b=1` subcase (`A=r, B=2q, t` even) and that
   §3's lift is *not* covered (its credit `ty` does not contain the old credit `4yt`; quotient 4).
5. **§0 Review line:** update after reviews; Label "§6 PROVED elementary, using §2" is right in substance
   (§2 re-checked here, still otherwise unreviewed by a second lab-review).

## 3. Parent's proposed corollary

*Claim:* for a fixed terminal payment (fixed `x′`, `pC`), at most one old direct level supplies a small no-release
predecessor; so a chain of distinct such low starts cannot retain the same second denominator to that `x′` while
nesting credits. **Correct, and slightly stronger.** Rigidity (no minimality needed) gives `h=1`, `v=k′=4x′−p`,
`x=Gdv=Ck′`, so the level `k=4Ck′−p` is unique. Moreover two lifts with the same x and the same second denominator
`pC` have the same triple (third forced by `4/p−1/x−1/(pC)`), so "distinct" starts cannot even be distinct triples;
with minimality the lift data are unique too (`j=k′−x′/C` fixed, `Gj` a square with G squarefree ⇒ `G=` squarefree
kernel of j, then d, y). Caveats to state: each start must satisfy the rigidity hypotheses (`hv,y≤p^.16`, unpaid,
second slot exactly `pC`), and "nesting" must give `G_i d_i | K′` for the terminal credit K′ (transitivity of credit
divisibility along the chain); starts whose transfers do not retain `pC` (e.g. §5's first arrow) are untouched.

## 4. Replay (EVIDENCE only; asymptotic thresholds not met at these p)

Scratch `mktemp -d` (`/tmp/hinge_opush.2C2z`), uv, `ulimit -v 1e6`, single process, each run <25 s. Script enumerates,
for primes `p≡1 (4)`, every unpaid lift (1) with `hv≤H, 2≤y≤H` (via divisors d of `hp+v`), all retained-`pC`
completions with `Gd|x′` (exhaustive over w), unrestricted-minimum test (exhaustive Type I/II, debt `<y`), the
statement-1 lift, and (15) with `A+B≤H`.
* H=6, p<6·10⁴: rigidity violations only at p≤257; equivalence mismatches only p=61.
* H=12, p<6·10⁴ (27354 unpaid lifts already at p<6000): rigidity violations stop at p=13417 (all at
  `hv,y` far above p^.16); one S1⊄S2 case (p=1433, `h=2,v=5,G=10,d=9,y=9`, small-p rigidity failure); all 72 S2⊄S1
  cases are failures of minimality only (§2 sizes unmet), never of the paid-lift construction.
* In-range check `A=1,B=2,t` even, four primes `p≈10⁸` (`v=3≤p^.06`): no debt-one lift at k (y=2 minimal),
  payment identity holds, old third denominator nonintegral.
Not checked: §§1, 3, 4, 5 supply/BV arguments; effective threshold value; any p with `v≥7` in range (p≥1.2·10¹⁴).
