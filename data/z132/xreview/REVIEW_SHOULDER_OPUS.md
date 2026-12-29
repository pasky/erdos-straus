# Cross-lab hostile review — z132 SHOULDER (Opus) at `6ae1bf278`

Reviewer: Claude Opus (side agent z132-rshoulder). Author lane: Astra. Object: `notes/z132/SHOULDER.md` at `6ae1bf278`
(diff `471e59584..6ae1bf278` = this note only; no scripts or data were committed). Dependency read: `notes/z132/PUSH.md` at
`f4b35986b`, CHARGE §3, MESH §§0–1 and THREE §§0–1 at `471e59584`.

**Verdict: ACCEPT-WITH-FIXES** (only form and precision fixes; no mathematical error found). Triage **NULL** agreed;
STATUS delta none agreed. No CLAIMED proof of ES, no major flaw.

## 1. §1 lemma (elementary divisor lock): checked line by line, independently re-derived

Setup: `kt=p+4W²`, so `t≡3 (4)`, `4x=k(t+1)−4W²`, `x≡−W² (k)`, exhibited II lift `F=1,u=W` (credit `(W,x)=1`).

* Multiplied congruences `II: k|v+ah²`, `I: k|v−4W²ah²` — correct (use `4x≡p`, `(p,k)=1`, `x≡−W²`).
* `v≥k/2`: `Fa²≤(Fa)²=(x/v)²≤(2x/k)²=p^{o(1)}` since `x/k≤(t+1)/4`; then `4Fu²<k` kills I, and II gives
  `k|4(Fu²−W²)` hence `Fu²=W²`, so `F|(W²,x)=1`, `u=W`, `a=1`. Correct, and gives the uniqueness.
* `v<k/2`, II: `ah²>k/2`, `Fv²≤(x/a)²≤(2W²x/k)²=W⁴p^{o(1)}≤p^{.6+o(1)}`; times `Fv`: `k|Fv²−W²h²`, both sides `<k`,
  so `Fv²=W²h²`; `(W,Fv)=1` (as `Fv|x`) forces `W=1`, excluded. Correct.
* `v<k/2`, I: `r,s` integral (s via multiplying by `Fv`) — correct. **Positivity of r**: the note only rules out
  `r=0` (which gives `W²|v`); `r<0` needs the extra line `v≥k+4W²ah²>k/2`. Fix (a).
* `Fv²≥k−4W⁴h²≥k/2` (uses `s≥1`, `W,h≤p^.15`); `rFv=(t+1)W²h²−s` verified algebraically from `4x=k(t+1)−4W²`;
  `Fr²s≤2(rFv)²/k≤2(t+1)²W⁸/k` — correct (uses `4W⁴h²≤Fv²`).
* (1): `rFv≡−s` and `ks≡Fv²`, `kt≡p (mod W²)` give `tFv²≡ps` and hence `W²|s(pFr²−ts)`. Verified. Nonzero and positive
  since `s≤Fr²s≤p^{.2+o(1)}` for `Y≤p^.15`, `t=p^{o(1)}`. Divisor bound then gives `p^{o(1)}` W per `(F,r,s,t)`;
  the number of triples with `Fr²s≤B` is `≪B log B` (zero if `B<1`). Count `≤(1+Y⁸/p)p^{o(1)}` correct.
* Exponent bookkeeping: `.15·6=.9`, power saving iff `α<1/7`, automatic for `2(t+1)²W⁸<k` i.e. below 1/8 (= CHARGE (2)
  with `R=W²`). Correct.

**§1 label PROVED (elementary): agreed.**

### Replays (C brute force of the unrestricted minimum over both types, all `F|x`, all `a|x/F`, all `h≤W`; one process, <1 s each, `ulimit -v 1e6`, scratch `mktemp -d`)
1. **Lock sweep, large toys**: `p∈{1000000000121, 1000000000169, 10000000000129}`, all `t≡3 (4)` up to 99, `2≤W≤2000`
   (up to `p^.275`), all integral levels with `(W,x)=1`: 5,870 levels, **0 exceptions**, exhibited lift found every time.
   The true exceptional set is far sparser than the lemma's bound (expected; the bound is only an upper bound).
2. **Failed minimizers, small toys** (mechanism check outside the asymptotic regime): seven primes `10⁵–10⁷` (all ≡1 mod 8,
   primality checked), `W≤400`, `t≤99`: 1,809 levels, 442 with a competitor. Every one of 550 Type I competitors with
   `v<k/2` satisfies the integrality/positivity of r,s, the identity `rFv=(t+1)W²h²−s` and `W²|s(pFr²−ts)≠0`; every Type II
   competitor violates the size hypothesis the proof needs (`Fu²≥k` or `W²≥k`, resp. `Fv²≥k` or `W²h²≥k`). 0 failures.
   (An initial reported identity failure was an `__int128` overflow in my checker; recomputed modulo `W²`.)
3. **Constructed exceptions in the band** (reverse-engineered from `(W,h,t,r,F)` and divisors `s` of
   `W⁴h²((t+1)²h²+4r²F)`): 553 Type I exceptional levels, all confirmed independently by the brute force (min debt `<W`),
   all satisfying (1); 497 lie in the proof's hypothesis `Fv²≥4W⁴h²` and all of those satisfy `Fr²s≤2(t+1)²W⁸/k`; none
   violates the explicit automatic threshold `2(t+1)²W⁸≥k`. 167 have `W` in `(p^{1/8},p^{1/7})`, e.g. the hand-checkable
   `p=280984577, t=3, W=16=p^{.1425}, k=93661867, x=93661611=3·5717·5461`: Type I lift `F=3, u=5717·4`, debt 4, with
   `r=s=1` and `W²=256 | 3(p−1)`. Some have exponent as low as `.096` (`p=20141461, t=11, W=5`), because the
   `(t+1)²` factor is not negligible at toy size. **Conclusion:** in the 1/8–1/7 band the statement is genuinely an
   exceptional-set statement, never a pointwise lock; the note's wording should keep this visible (fix (b)).

## 2. §§2–3 (release of a medium prime l; larger PUSH range): checked at careful-sketch level

* Sizes: `G=(m+H²)/20∈[m/20,m/16]`, `W=G/l∈[51.2p^{.07505}, p^{.1311}/20]`, `W/H≥3.2p^{.025}`, `W>17X`;
  `8·.1311=1.0488`, so exceptions `p^{.0488+o(1)}` vs supply `Q/(Lw⁴)=p^{.05−o(1)}`. This, not `1/7`, is the binding
  constraint (`8β_W−1<.05`, `β_W<.13125`, hence `m≤p^{.156}` with the l band). The note says so in §3; fine.
* `t|p+4W²` ⇔ `H²≡−m±10lZ (t)`; product `m²+100l²p≡5 (8)`, prime to `5p` (`m≡1 (5)`, `p∤m`); its squarefree part is
  `≡5 (8)`, not 1, 3 or 5, so a ramified prime outside `2,3,5,p` gives independence. Correct.
* `(W,(t+1)/4)=1` ⇔ no `r|(t+1)/4` divides `m+H²` (all `r≥7`, `r≠l`); `(H,m)=1` ⇒ `(H,G)=1`, `(W,m)=1` and l∤H. Correct.
  Excluded q-classes: ≤2 of `r−1` for `r≥7`, 1 of 2 at 3. Mertens on the union of the `O(L)` primes gives `≫w^{−2}`.
* GRH margin: modulus `40l·t·∏r≤p^{.02495+o(1)}` against `√Q=p^{.025−o(1)}`; relative error `p^{−.00005+o(1)}`.
  The o(1) losses (P `≤p^{w e^{−w^{.98}}}`, `L^{O(1)}`, Bonferroni `exp(O(w²))` terms/moduli) are genuinely `p^{o(1)}`.
  Bonferroni tail `(2 log w+O(1))^j/j!` at `j≈100w` negligible. Second moment `≫w^{−4}`; `r|m, r>L²` loss `O(1/L)`.
* l band reciprocal sum `≈½ log(.02495/.0249)≈.001`: a positive constant as claimed (tiny, irrelevant asymptotically).
  Each q has ≤6 such l. Deletion: per exceptional W, `p^{o(1)}` root classes of `H²≡−m (W)` (needs `(W,m)=1`, given),
  ≤1 H each since `W>17X`; H fixes q (at fixed P), G, l. Correct and indeed works at each fixed P.
* PUSH §1 lemma (dependency, unreviewed at `f4b35986b`): re-derived line by line. Both multiplied congruences, the
  I-equality exclusion via `4∤d`, the large-v/large-a split (in I one has `max(y²v,4Gaz²)>k`, so PUSH's `k/(4GW²)` is
  right), and both size steps hold. At `h=5,y=H`: `d≡2 (4)` from `p≡1 (8)`, `(H,G)=1`, `x₁/k₁≤(m+H²)/(4H²)≤m/(2H²)`,
  and `16C²G²H⁸≲m⁴H⁴/64` vs `k₁≥pH²/m` needs `5α+2β<1`: `.78+.10=.88`. `k₁<p` from `m>H²`, `4G<p`. Correct over the whole
  range `m≤p^.156`; nothing else in PUSH §§2–3 depends on `m≤p^.124` except the opening lock, which SHOULDER replaces.
* **End-to-end toys** of the first arrow: 500 instances (`p` in the six Mordell classes mod 840, `10⁸–2·10¹⁰`; `m|5p+1`,
  `m≡11 (20)`, `100<m<10⁵`; `H≡3 (10)`, `(H,m)=1`; prime `l|G`, `l∤m`; prime `t≡3 (8)`, `t|p+4W²`, `(W,(t+1)/4)=1`).
  All arithmetic identities asserted (`k₀,k₁≡3 (4)`, `<p`, `x₁=Gd`, `5k₁=1+dH²`, `W|G`). Brute force: at `k₁` the minimum
  is H with the full-credit lift `(F,a)=(G,d)` among minimizers in **500/500**; at `k₀` the minimum is W uniquely at
  `F=1,u=W` in **499/500**, the failure at `p=109704121, W=458=p^{.331}` (far outside `p^.15`) is a Type I competitor
  `F=262815, a=3, h=262` which I verified satisfies (1) with `r=254783`. 297 of the 350 instrumented instances had W beyond the automatic
  threshold `2(t+1)²W⁸<k` and still locked.

## 3. Required fixes (by location)

(a) §1 proof, "Both are positive": add `r<0 ⇒ v≥k`, contradicting `v<k/2`; state the two congruences `kt≡p`,
`ks≡Fv² (mod W²)` used for `tFv²≡ps`.
(b) §0 Result: say "for all but `(1+Y⁸/p)p^{o(1)}` roots `W≤Y`" (pointwise only below 1/8); add that the application
needs the stronger `p^{8β−1}<p^{.05}`, i.e. `β<.13125`, which is what fixes `.156`.
(c) §2: state `l∤40Pt` and `l≠q` (P's primes are `<P=p^{o(1)}<l`; `q>l`), needed for the reduced class mod `40l`.
(d) §0 Label: list quadratic reciprocity, Bonferroni and partial summation; for the first two arrows cite PUSH §1 (elementary)
and PUSH §§2–3's MESH supply/discrepancy interface rather than "PUSH §§1–3", whose conclusion is THREE-conditional.
(e) §0 Scope: add "numerically vacuous" (margins `.00005`, `.0012` against `p^{o(1)}` losses), as PUSH does.

## 4. Coverage and not checked
Checked: §1 fully (by hand + replays 1–3); §2 sampling at exponent/careful-sketch level; §3 deletion and PUSH §1
interface by hand; end-to-end toys of the first arrow. **Not checked:** GRH inputs, MESH discrepancy and weighted interface,
THREE/INTERSECT/SIDESTEP/Hughes (later arrows), any numerical realization of the asymptotic ranges (toys are far below
onset), priority, and PUSH §4. Scripts were scratch only (not committed, per the brief).
