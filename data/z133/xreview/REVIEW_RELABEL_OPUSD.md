# Review D of z133 RELABEL at `dd0860926` (independent hostile, Opus)

Target: `notes/z133/RELABEL.md` at `dd0860926`. Diff reviewed: `0a10f7b67..dd0860926` (commits `481d3a3d9` §6 prime-saving
correction; `dd0860926` new §8 plus §0 Result/Label/screen edits). That range touches only the note: no scripts or data.

**Verdict: ACCEPT-WITH-FIXES** (only minor wording, label and triage fixes; no mathematical gap found in the reviewed range).
No CLAIMED proof of ES; nothing here bears on ES directly. Triage as proposed: BARRIER-SCOPED / METHOD-CX, STATUS delta none.

## 1. §8 exhaustiveness (the imprimitive alternative): checked, correct

* I re-derived §4 Necessity line by line, since §8's dichotomy relies on it with size parameter `p^.06`. The identities in (10)
  `hK=v+dL`, `K=k+4C(W−v)`, `D|Gw(Hv−hV)`, `D|dw(Hk−V)` hold (`D|Gdw` from `FD=Cw`). The only use of `(h,v)=1` is the
  nonvanishing of `Hv−hV`, through `h|H, v|V|W ⇒ W=v`. So when `g=(h,v)>1` and `Hv≠hV`, the §4 argument runs unchanged:
  `W>v` gives a debt-1 lift at the old level k (`v/J≡−1 mod k`, `v/J|x`), contradicting minimality, and `W<v` forces `L=0`,
  `h=1`, contradicting `g>1`. The remaining case is `Hv=hV`, as §8 says. The sizes (`T⁸=p^.48`, `p^.76` vs `p^.24`) hold.
* §8 Algebra: `(h,y)=1 ⇒ g|d`; `H=ta, V=tb`; `L=y²+4GgM(j−g)`, `D=td₀L`, `L>0` from `D>0`; `(L,g)=1`; `tL|Ggw ⇒ L|Gw|Gj`;
  `j>g ⇒ L>4GgM>Gj` is a contradiction; then `m=4GgMj−L`, `md₀=ap+b`, `4FHV−1=m/L≡−1 mod 4M`, `m<gy²`, `m≫GT`. All verified
  by hand and symbolically (§4 below).
* **Structural cross-check (worth one sentence in the note).** Every imprimitive lift `(G,h,v,d)` gives the same three
  denominators and the same debt as the primitive lift `(Gg²,h/g,v/g,d/g)`, whose credit is `gGd`. §8 has `FD=Cw` with
  `w<j<g`, so `g∤w`. Hence the §8 payments are exactly the ones that cover the smaller imprimitive credit `Gd` but never the
  primitive credit `gGd`. This matches §4 applied to the primitive relabel, whose `L=0` branch dies because `q|g, q|y`
  contradicts `(g,y)=1`. The note's example says this ("does not retain the larger old credit `9d₀`"), but the general
  equivalence is not stated. Stating it would also show that "primitive" in §4 loses nothing if the credit is taken
  maximally.

## 2. §8 counting (17): checked, correct

* Brun–Titchmarsh step: `(a,m)=1` by `(a,b)=1`, and the class is reduced for `p>m`; `m<gy²≤P^.15`, so `log(P/m)≫log P`; and
  `m/φ(m)≪log log m=(GT)^{o(1)}`.
* `r=(G,L)=(G,y²)`: r is squarefree by minimality (debt reduction `(G/q²,q²d,y/q)`), hence `r|y`. Also `(E,l)=1` from
  `r=(rE,rl)`, so `L|Gj` gives `l|j`, as used.
* Bullet 1: `rz²=l+4EgM(g−j)` holds, `z²≤9ET/r`, the factorisation cost is `τ₄(≪UT)`, and the weight
  `(rUT)^{1/4}(UT/r)^{1/2}/(rU)=T^{3/4}r^{−5/4}U^{−1/4}`. The power trick converges for any η<1/4, so large G is covered.
* Bullet 2: `l>(GT)^{1/4}` with `l<g≤√(2T)` gives `G≪T`; `u<gT^{−1/4}`; `Λ=4EgMu−1≥3E√T` since `gM≥√(g²M)`; and
  `z≤3√(ET)≤Λ`, so there are O(1) values of z per root class. The sum `∑_g (T/g²)·gT^{−1/4}` is `T^{3/4}log T`. Total
  `(P/log P)T^{−1/4+o(1)}`.
* Example: `p=239d₀−10`, `11|d₀`, `G=1,h=3,v=30,d=3d₀,y=11`. Verified: (1), `k=121d₀+10`, the alternative representation
  `(9,1,10,d₀)` with identical denominators, the payment `F=6,H=1,V=10,D=d₀,K=d₀+10` (`4/p=1/(60d₀)+1/(6pd₀)+1/(60p)`), and
  the ★ `u=10,w=d₀,t=6`. HINGE §2 uses squarefreeness only in three places, at `Y|G` (`121∤9`), at `Y|Gz² ⇒ y|z`
  (`121|9z² ⇒ 11|z`) and at uniqueness. So the adapted HINGE §2 gives minimum 11 (not unique) for large p, as claimed.

## 3. §6 correction (prime saving): checked, correct and necessary

* The pre-fix bound `P T^{o(1)}(T^{−1/6}+(log P)/T)` did **not** support the unchanged sentence "negligible among primes
  of the dyad if `T≥(log P)^{2+ε}`": that sentence needs `T^{1/6}≫log P`. The fix supplies the missing `1/log P`.
* Brun–Titchmarsh: `p≡−K mod m=4WrD/(d₁d₂)`. This is correct, since `n≡0 mod D/(d₁d₂)` and `(D,rw)=d₁d₂` by `(r,w)=1`.
  The bound `m≤32T⁶≤P^.6` holds for `H≤T³`. The class is reduced by `(K,W)=(A,W)=1`, `(K,r)=1`, `(K,D)=(K,V)=1` and K odd.
  The saving replaces the integer count consistently, because `D≍HT` and `W≍T`.
* H-ranges: for `H>T³` the weight is `log P+T²/T³` with no saving, which gives the `(log P)/T` term. For
  `T^{1+δ}<H≤T³`, keeping the progression estimate with the saving gives the `T^{−δ}/log P` term, and the short-H ranges
  give the same. I also rechecked the unchanged §6 core: `A|C⇒★`; `Hw=1⇒D=A`; `D≥HK/2`; (14) and its nonvanishing; both
  one-small-divisor ranges; the identity (15) given `ed₁d₂=D` and its nonvanishing; `b|u`, `V|v`; and `1+5δ=2−δ`.
* §0 Result (§6) and the Label (BT added, "elementary" dropped) now agree with the proof.

## 4. Independent replay (scratch `mktemp -d`, `ulimit -v 2000000`, `timeout 60`, one process, about 5 s each)
* sympy: with `h=ga, v=gb, d=gd₀, k=(v+dy²)/h, p=4Gdv−k, W=jb, K=4CW−p`, all of these are identically 0: `KH−(V+D)`,
  `FD−Cw`, `FDV−CW`, `4FHV−1−m/L`, `m−(4GgMj−L)`, `md₀−(ap+b)`, `y²−L−4GgM(g−j)`. The (15) residual is
  `e·(ed₁d₂−D)`, so (15) holds exactly when `ed₁d₂=D`.
* Example family at the 4 smallest primes `p=239d₀−10≡1 mod 840` with `11|d₀`
  (`p=11670121, 13878481, 27128641, 29337001`):
  * Minimum debt at level k: a search over `F|x`, `a|x/F`, `z≤11` with `(z,x/(Fa))=1` and `k|T+4Fa²z²` (`T∈{1,p}`) gives
    minimum 11 at each p, even though these p are far below HINGE's size range.
  * An **exhaustive** enumeration of all z=1 Type II payments `x′=FDV`, `K|V+D`, `0<K<p`, with credit FD divisible by
    `3d₀` (=lcm(C,11)) returns exactly one payment per p, the planted `W=20` (`j=2`) one. So §8's dichotomy is exhaustive
    at these instances.

## 5. Required fixes (all minor)
1. **§8, Theorem, last sentence** ("The arithmetic and count only require that the new credit be a multiple of the old
   one"): this overstates. The exclusion of `Hv≠hV` (the `W>v` branch) and the squarefreeness of r both use the
   unrestricted minimality of y>1 at k. Say "…a multiple of the old one, together with the minimality of y at k; the count
   does not use `y|FD`".
2. **§0 Label (§8 example)**: "HINGE §2 for its example" should read "the proof of HINGE §2, adapted to the non-squarefree
   `G′=9`", because the example lies outside HINGE §2's stated hypothesis that G is squarefree.
3. **§0 Triage**: does not mention §§6–8. Add e.g. "§§6,8 BARRIER-SCOPED (power-sparsity of non-★ / imprimitive exits),
   to be merged with the §§4–5 FRONTIER §6 line". Also update `Review:` to point to the cross-reviews.
4. **§8 opening** ("It gives a short, paid Type II label"): "short" is vague. Say "the new payment's label `4FHV−1=m/L`,
   with `m<gy²`, on the reduced shift `ap+b`".
5. Optional: state the imprimitive↔primitive relabel equivalence of §1 above, either in §8 or after §4's primitive remark.

## 6. Coverage and what was not checked
Checked: everything in the diff range, i.e. §0 edits, §6 (correction plus the unchanged core proof) and §8 (algebra,
both counting bullets, the example), together with the §4 Necessity proof that §8 depends on, and the squarefree uses in
HINGE §2.

Not checked:
* RELABEL §§1–3, 5 and 7, which are outside the range.
* HUB/COSINE inputs.
* Explicit Brun–Titchmarsh constants and onsets. All results here are asymptotic and numerically vacuous at replayable p.
* Priority or literature.

Small-p replays cannot test the asymptotic size arguments. They are sanity checks only. No master file quotes RELABEL at
`dd0860926` (`git grep` empty), so there is no consistency debt.
