# REVIEW_CORRIDOR_OPUSC — hostile cross-model review of CORRIDOR §6 (round two)

Reviewer: Claude Opus (side agent `z123-rcorridorc`). Author: Astra. Pin: `6fe41a868` (`notes/z123/CORRIDOR.md`).
Scope: the second-round diff `b5e0be5dd..6fe41a868` only. That is the new §6 ("B gap at r=3"), the §0 Result, Label
and Scope edits, and the ∎ added to §5. §§1–5 belong to the earlier reviewer. I used them only as interfaces: (5), the
four switch bounds of §5.1, the switch rule of §2, and the signed target and shapes of LOAN §§2–3.

**Verdict: ACCEPT-WITH-FIXES.** The fixes are all expository. I found no mathematical error. **No CLAIMED proof, no
major flaw.** Triage NULL is acceptable; I would suggest BARRIER-SCOPED (one FRONTIER §6 line), at the
orchestrator's discretion. STATUS delta: none (agree).

## 1. What was checked, line by line

**Setup.** The f touch lies inside a B-run of P. Proper matches then make D's f prefix end in A and C's f suffix start in
A, so the f join merges A's. On g the block is flanked on D and C by A, so `B^(−m)` survives and the walk is already
freely reduced. LOAN §3 then applies, with the negative syllable on g's B, and the winding count allows only run counts
(3,5) or (5,3). Both are handled. Orienting by reversal so that G starts `A^S B^(−m)` is legitimate, and in the
three-run case either end can be used. The join cannot lie in a B-run of F, so §6.1 together with §6.2 covers every
join position. The proof is symmetric under exchange of tapes, since `HF=GH ⇔ HG=FH` (as `H²=p`).

**Rotation.** By hand: `L⁻¹BL=A` and `L⁻¹AL=B` exactly. A sympy check gives `L⁻¹(B^j A^(−S) H A^i)L = −(the §6.1
product)`, so the displayed center matrix is the true relative matrix up to sign.

**The four switch bounds after rotation.** These hold provided they are read in the unrotated chart, where the initial
test point is still negative. There the prefix ends in B, `I = z = 2k + z′` with `z′∈(−1,0)`, and on g `J = 2l + z′`.
These are exactly §5.1's "last B" case. A random test (2·10⁵ words, initial points −1 and −1/p-type) gives
`min e·(N+1) = 1.09 ≥ 1`. This is an interface plausibility check, not a proof audit.

**(9).** Re-derived independently:
* the C point: unrotated f lies in `(0,1)`, so rotated `x<−1`; on g, `y=−1/(z+2l)∈(−1/(2l),−1/(2l+1))`;
* the D point: `x>1` and `y∈(1/(2j+1),1/(2j))`;
* the P points: `−1/J∈(−1/(2l−1),−1/(2l))` and `1/J′∈(1/(2j),1/(2j−1))`.

The cyclic order of the four points is reversed by M, so the pole `v/c` lies in `(−1/I,1/I′)`. Hence `c≠0` and `|v|<c`.
The numerator `ux+b` is positive at some `x<−1` and some `x>1`, so `|u|<b`. Writing `c=(b−u)J−v+s(bJ−v)` and the exit
analogue gives both lower bounds. ✓

**§6.1.** The following all check:
* sympy: `u=2S`, `b=p−4iS`, `c=1+2ju`, `v=2i−2jb`, with `c>0` fixing the sign;
* by hand: `m(b−u)<b+1`, `2i>(2m−1)(b−u)−1`, `b≤4S` (for all `m≥2`), `E≥4S−b` with E odd so `E≥1`, and (10).

Five-run G:
* `tE=S+Z−yq′` and `t(x+mE)=hZ+mS` hold by hand from LOAN (4). Sympy shows both lie in the Gröbner ideal of `HF=GH`.
* `S>2hZ`, then `2(x+mE)+b<(2m+5)S≤(4m+2)S+1`. ✓

Three-run G:
* `tQ=mS+zw` and `x+mE=Q` lie in the ideal of the full equation (sympy Gröbner reduction gives 0).
* `3zw≤Q+1`, hence `2Q≤3mS+1`, which contradicts (10) for `m≥2`. ✓

**§6.2.**
* (11) is exact for the product as written (sympy, no sign).
* Five-run case:
  * `u=−a`, `a=2(yq′−Z)>0` and `q=q′+2ma`, so `c=q′+2la>0` (which fixes the sign);
  * `q′≤3a/4` and `a≥4` (see F3);
  * `(m−1)b<q′+ma`, `2x+b>(2i−1)q+a`, `2x≤(q+1)/2`, and the contradiction for every `m≥2`. ✓
* Three-run, middle join, sign claim. Sympy gives
  `L⁻¹ B^(−l) A^Z H (A^(k−i) B^z A^w)⁻¹ L = [[−u′,b′],[c′,v′]]` **exactly**, where `(u′,b′,c′,v′)` is (11) at the
  reversed data `(w,z,k−i,Z,l)`. Its difference from the front product lies in the ideal of `HF=GH` (Gröbner reduction
  0 entrywise). So "u,v negated, b,c unchanged, common sign" is correct. The closure holds with sign `+`
  (`F₁₁=G₂₂>0`).
* `u≠0`: `tE=S` gives `qE−p=4x(4txS−tp−S)=0`, which contradicts `q≡3 (4)`. ✓
* (12): both lines re-derived from (5), entry paired with the l-bound and exit with the j-bound. ✓
* At `r=3`:
  * Cauchy gives a left side `>4/16`, and the right side is `≤2/(3b)≤2/9` for `m≥3`, so `l=j=1`;
  * `|3U−V|<1+1/b` and `1+|U+V|<R≤(4+1/b)/3−|2U+2V/3|`, so `|U|<(1+1/b)/3` and `|V|<(1+1/b)/2`;
  * `|u|≥2` gives `b≥6`, so both ratios are `<3/5`;
  * `4(√(2/5)+√(8/5))²/16 = 9/10 > 7/9`. ✓

## 2. Independent falsifier replay (bounded, one process, <2 min, <100 MB)

I enumerated exact integer solutions of `HF=GH` (any p, not necessarily prime):
* three-run G: 8376 solutions, all `k,z,w,t≤4`, `m≤4`;
* five-run G: 18634 solutions via LOAN (4), `S,Z≤12`, `y,h≤5`, `t≤24`, `m≤4`.

At every A-run join `i` and every split `l+j=m`, I built the normalized center matrix from the product and tested (9).
* **Zero** centers satisfy (9) in the five-run G case, or with the join in an outer A-run. This is consistent with §6.1
  and §6.2 excluding these for **every** r.
* All (9)-compliant centers have three-run G, the join in F's middle run, `m=2` and `l=j=1`.
* The minimal switch sum that (5) needs, sampled numerically, was `≥16` (`u=0` cases at composite p), and `≥38` at
  primes `p≡1 (4)`. Both exceed `4r=12`. A wider three-run box (`≤5`) gives the same picture.

The search is EVIDENCE of consistency only. It does not model the rest of P, nor actual donors.

## 3. Required fixes (by location)

* **F1 (§6, opening paragraph).** State that, as in §5, the switch rule makes both g boundaries switches, so the gap is
  a **full** B-run flanked by A on P. This is what makes (5) valid in the rotated charts (`J=2l−1+e`, `J′=2j−1+e′`).
  Also state that the switch bounds are read in the unrotated chart, where the initial test point is negative. The
  rotated initial point is `L⁻¹(−1)=+1`, so "still apply" needs this one sentence.
* **F2 (§6.2, three-run sign).** Replace the parenthetical ("conjugation … cancelling signs") with the explicit identity
  `L⁻¹B^(−l)A^Z H (A^(k−i)B^zA^w)⁻¹L=[[−u′,b′],[c′,v′]]`, noting the closure `HF=+GH`. Then conclude the sign by
  `(l+j)c = lq + jq′ > 0`. As written, "c−2ju=q>0 and c+2lu=q′>0" reads circularly.
* **F3 (§6.2, five-run case).** Give the derivations of `q′≤3a/4` and `a≥4`: from `Z≤(q′+1)/4` and `y≥1`,
  `a≥(3q′−1)/2`, and `yq′−Z≥3Z−1≥2`.
* **F4 (§6 proof of (9), minor).** Spell out the cyclic-order and pole step: the images of the four points are reversed
  cyclically, so `M⁻¹(∞)∈(−1/I,1/I′)`. Also replace "(strict positivity since p odd)" in §6.1 with "E is odd, hence
  `E≥1`".
* **F5 (§0 Review line).** Record this review.

Optional, and recommended: §6.1 and the five-run half of §6.2 never use `r=3`. Saying so explicitly ("for any r, the
gap forces three-run G with the join inside F's middle A-run") is a true strengthening, and it makes it clear exactly
where `r=3` enters (only in (12)).

## 4. Not checked
* §§1–5, including §5.1's proof of (5) and of the switch bounds: interface only, plus the random test above.
* The switch rule of §2 and LOAN §§2–3: the realizability of the signed target, the shape theorem and the
  winding-by-signs formula are taken as inputs.
* Upstream notes: EISEN, MINWIND, SPLICE, SWITCH, WINDSEMI, THREE.
* Whether any actual P carries such a touch.

Scripts were run from `/tmp` (sympy identities, Gröbner ideal membership, a bounded enumeration). They are not
committed, per the brief, which limits this commit to this file.
