# REVIEW_HINGE_OPUSI — hostile cross-lab review of HINGE §6 at `2931fa5f4`

Reviewer: Claude Opus (Pi side agent z132-rhingei). Author lab: GPT/Astra. Object: `notes/z132/HINGE.md` §6 (new in
`2931fa5f4`) and the matching §0 Result/Label edits. §§1–5 not re-audited (other reviewers), except that §6's 2→1
direction depends on §2 (lock) and on the §5 uniqueness remark, which I took as given.

**Verdict: ACCEPT-WITH-FIXES** (all fixes are wording/scope; no mathematical error found). **Triage:** BARRIER-SCOPED
(one FRONTIER §6 line, merge with EIGHTH/HINGE retention line); NULL for STATUS. STATUS delta: none. No CLAIMED proof.

## 1. Line-by-line check of §6 (by hand)

Setup (1) re-derived: `4/p−1/x=k/(px)`, minus `1/(phGd)` gives `(kh−v)/(pGdvh)=Y/(pGvh)`. `(h,y)=1` from `kh=v+dY`, `(v,y)=1`.

**Rigidity.** All steps verified:
* `R′=Ck′−x′` is the numerator of `4/p−1/x′−1/(pC)` over `pCx′`; `4R′=nk′−p`; `p∤n` since `nv=hp+dY`, `p∤dY`; `p∤k′`
  (direct). Hence `R′|Cx′`. `(k′,x′)|4x′−k′=p` so `=1`; any prime of `(R′,k′)` divides `x′`; with `C²k′=Cx′+CR′` this
  gives `R′|C²`. ✓
* `a=R′/(Gd)=hk′−w`; `a|h²Gd` from `R′|C²`; `4Gdj=k−k′` gives `a=dY−(4C−1)j`. ✓ (17): `j≡−d(Y−4hGj) (mod a)`
  so `a|h²Gj`; `dY+j=a+4Cj` and `a|hC` give `a|h(dY+j)`. ✓
* `j=0`: `Y|h²G⇒Y|G` ⇒ paid. ✓
* `j<0`: `(4C−1)|j|≤a≤hC⇒|j|<h`; `a≤h²G|j|` gives `4hGd−1≤h²G`, i.e. `d≤h/4+1/4` (note's `d≤h²` is weaker, true).
  `a≥4C−1≫p/Z`, `h|dY+j|≤Z⁵+Z²`, so `dY=−j`, `a=4CdY∤hC`. ✓ Needs `Z⁶<p` (up to constants).
* `j>0`: `j<v`; `4hGj<Y+j/d` ⇒ `G<(Y+1)/(4h)`; `a≤h²Gj≤Z³/2` using `hv≤Z`; `d≥p/(4Gv)≫p/Z³`. If
  `Y≠4hGj`, either `a≥d+j` (too big) or `a≤j−d<0`. So `a=j`, `Y=4hGj`, `h|y²⇒h=1`, `k′=v`, `R′=dY/4`. ✓
  **Remark:** the proof works verbatim for any `Z=p^{1/6−ε}`; `.16` is just a choice.

**1⇒2.** Credit `F′a′` divides `C′=F′a′c′=C=Gd` (h=1) and is divisible by Gd ⇒ credit `=C`, `c′=1`. `A=j`, `B=w`,
`v=A+B`, `R′=CA|C²⇒A|C=At`, `x′=CB`, `p=4ABt−A−B`, `k=v+4CA<p⇒A<B`. ℓ²|G ⇒ ℓ|y, and the replacement
`(G/ℓ²,dℓ²,y/ℓ)` is a genuine Type II lift at the same level (`F=G/ℓ²,u=dℓy`, gcd `(dℓy,dℓ²v)=dℓ²` since `ℓ∤v`; test
`p+4Fu²` unchanged), lower debt ⇒ contradiction. `y²=4gA`, g squarefree ⇒ `A=gb²`, `y=2gb`; `y|C⇔2|bt`. ✓

**2⇒1 (lift conversion).** `(A,B)|p`, so `=1`; `v=4ABt−p≡3 (4)`; `(y,v)=1` (primes of gb divide A). `y=2gb≤2A<v`.
`x=Cv`, `k=4x−p=4A²t+v=v+4CA`, `0<k<p` since `C=At>p/(4v)`. `kh−v=4CA=dY` (`dY=b²t·4g²b²=4A·At`). Unpaid: `Y=4g²b²`,
`4∤pgv`. Third denominator `pv/(4A)` ✓. §2 hypotheses: `(g,v)=(g,B)=1`, `G,v,y≤p^.06` ✓. Paid lift `x′=ABt`, `F′=t`,
`u′=A`, gcd `(A,AB)=A`, `V′=B`, `k′c′=V′+a′=v⇒c′=1`; identity `4/p=1/(ABt)+1/(pAt)+1/(pBt)` ✓ (★ with u=A, C=t);
credit `At=C`, `y|C⇔2|bt`. ✓ Ranges match exactly (`hv=v=A+B`, `y<v`).

## 2. Independent replay (one process, <60 s, <2 GB cap, scratch via `mktemp -d`)
For all primes `p≡1 (4)`, `p<60000`, all `h v≤14`, `2≤y≤14` with `(v,y)=(h,y)=1`: enumerated every unpaid start (1) via
divisors of `hp+v`, and every retaining payment via divisors `R′|C²`, `k′=(p+4R′)/(4C−1)`, `Gd|x′`, `R′|Cx′`.
* 6032 retaining pairs; 5934 satisfy the rigidity conclusion exactly; the 98 others all have
  `max(hv,y)≥2.04·p^.16` (outside range), all with `j>0`, small d (≤83); none with `j≤0`. Consistent with the proof.
* For rigid pairs with brute-force minimal debt (all Type I/II lifts with debt `<y` searched): 4090 cases, the 1⇒2
  conversion (squarefree G, `A=gb²`, `y|C⇔bt` even) held in **all** (0 failures).
* Converse: 2143 solutions of (15) (with `A+B,y≤14`, no p^.06 cap); 72 not realised as minimal starts, last at
  `p=58741`, e.g. `(A,B,t)=(2,9,816)`: debt 3 `<y=4` exists. This is the expected failure of §2's lock out of range
  (`p^.06≈1.9` there): **"sufficiently large" is genuinely needed**, and the threshold is not stated.
* Pair-form congruence lemma: `−(u+B)` is a non-square mod `4uB` for all coprime `u,B<60`, `u+B` odd (used in §4 below;
  general case follows from FRONTIER §2.1 T1 `R*(m²)=0` by lifting a square root to an odd m).

Not checked: §§1–5; effective threshold; anything beyond `p<6·10⁴` (where the p^.06 range is vacuous — the replay tests
the algebra, not the asymptotic regime).

## 3. Corollary proposed by parent (checked by hand, no computation)
"For a fixed terminal payment (x′, pC) at most one old direct level supplies a small no-release predecessor." **True** in
the rigidity scope (unpaid, `hv,y≤p^{1/6−ε}`, `Gd|x′`, p large): `h=1`, `v=k′`, `C=Gd`, so `x=Gdv=Ck′` and
`k=4Ck′−p` are fixed. Stronger: the old **triple** is fixed — `A=k′−x′/C` is fixed and the third term `Y/(pGv)=4A/(pv)`
is independent of the split, so all such predecessors are the single triple `(Ck′, pC, pk′/(4A))`. At lift level several
parametrisations may exist (`G→G/ℓ²`, `y→y/ℓ`, same triple, lower debt), but the minimal one is unique (`G`=squarefree
part of A). **Fix to the chain sentence:** "a chain of distinct starts cannot…" is true for distinct *triples/levels*, false
for distinct *lifts* — the ℓ²-reshuffle gives distinct same-level lifts retaining pC with nested (equal) credits. State it
as "all such predecessors share one level and one denominator triple; no multi-level chain retains pC to x′". The
small-start bound must apply to every link, and credits must nest into x′ (that is what feeds `Gd|x′`).

## 4. Pro/con implications
* **Pro:** genuinely pointwise and elementary; no exceptional set; rigidity needs no minimality and shows every low
  no-release retaining payment is a ★ hit `(A,B,t)` with `A+B≤p^{1/6−ε}` — a clean barrier: this move is ★ in disguise.
* **Con / falsifier:** (15) at every large p is *harder* than known results: if `p≡1 (8)` and `(q/p)=1` for all primes
  `q≤p^.12`, then p is a square mod every `4AB≤(A+B)²≤p^.12`, so (15) fails (pair-form lemma). Hence "(15) for all large
  p" implies least quadratic non-residue `n(p)≤p^.12` for `p≡1 (8)`, beyond Burgess (`p^{1/(4√e)+ε}≈p^.152`). Unconditional
  pointwise use of §6 as a descent step is therefore blocked at least at Burgess strength (fine under GRH). The F1 screen
  for §6 should say this. The §0 claim "Neither (15) at every large p … is claimed" is correctly scoped.

## 5. Required fixes (by location)
1. **§6 (15):** "A=g b², g squarefree" is vacuous (unique decomposition). Rewrite: "b² the largest square dividing A";
   equivalently `p≡−(A+B) (mod 4AB)` and (`4|A` or `p≡−(A+B) (mod 8AB)`).
2. **§6 orientation remark:** for debt-one lifts swapping `a′↔V′` is again a Type II lift (`k′|p+4F′V′²`), so "pC in
   the second slot" equals "pC among the denominators"; orientation only fixes which divisor is called the credit. Reword.
3. **§0 Result / §6 head:** "above an absolute threshold" — say the threshold is effective but not computed; the lock
   genuinely fails at moderate p (replay: `p=58741, (2,9,816)`).
4. **§6 rigidity:** note it holds for `Z=p^{1/6−ε}`; `d≤h²` can be `d≤(h+1)/4`.
5. **Screens table / §6 Interpretation:** add the least-non-residue falsifier of §4 (Burgess barrier for (15) pointwise).
6. **Corollary (if added):** phrase as in §3 (unique level and triple; not unique lifts).
7. **Review line:** record this review; still owed: none for §6 beyond this per AGENTS (scoped barrier).
