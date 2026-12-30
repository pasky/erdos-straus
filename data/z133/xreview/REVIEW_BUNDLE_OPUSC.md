# Hostile review C (Opus) — z133 BUNDLE §6 at c8ed66df6

Reviewed: `git show c8ed66df6:notes/z133/BUNDLE.md` in full. The delta `227276e5b..c8ed66df6` restricted to the lane note,
scripts and data is **only** the new §6 (+20 lines in `notes/z133/BUNDLE.md`; no scripts or data). §§1–4 were reviewed
earlier (`data/z133/xreview/REVIEW_BUNDLE_OPUS.md`, at 0686421dd); §5 (227276e5b) has no review on disk that I could find.
Here §6 is checked line by line, together with the parts of §5 it uses: §5.1 (f, (8)), §5.2 ((9)), and §5.3 (the
f-symbol exclusions, the divisor count and both conics).

**Verdict: ACCEPT-WITH-FIXES.** Triage **NULL** agreed (STATUS delta none). There is no CLAIMED proof and no major flaw.
Every deduction in §6 replays. The fixes are about scope: the §6 consequence says nothing on typical arrivals, and the
event that would make it say something is not available by GRH-scale tools. The note should say this. There are also a
few form items.

## 1. What §6 claims (restated)

Notation: `x=Gav`, `u=az`, `v/a=v₀/a₀` in lowest terms. On the §5 arrival population:

* (10): `z·min(Ga, Gv, a₀v₀) > Y^{1−ε}` for every cheaper lift, with the §5 count `Y/l^22` unchanged.
* With `Q=P⁺(x)` and `M=x/Q`: the unrestricted middle minimum is `≥ min(y, Y^{1−ε}/M)`.
* If `M≤Y^δ`: the Type II minimum is exactly y, and every cheaper Type I lift has `Q|a`, so it credits Q.
* Nothing forces an arrival with `M≤Y^δ`.

## 2. Line-by-line checks

1. **First quantity, `zGa=Gu`.** This is the price, and (7) gives `Gu>Y^{1−ε}` in both types (Type I even `3/2−ε`). ✔
2. **Second quantity, the "dual" orientation.** Multiply `k|T+4Ga²z²` by `4Gv²`. This gives `4Gv²T+16(Gav)²z²`, and
   `(4x)²≡p² mod k`, so `k|4Gv²T+p²z²`. For T=1 this is `k|4Gv²+p²z²`. For T=p, cancel p using `(k,p)=1` to get
   `k|4Gv²+pz²`. ✔ The size is `≤4Y²+p²·4Y²≤p³` once `Gvz≤Y^{1−ε}` (so `z,Gv≤Y`). ✔ The deletion works as follows:
   * there are `O(B log²B)` triples `(G,v,z)`;
   * each N has `Y^{o(1)}` divisors that could be k, by §5.3 / (9) (ω(k)≤4+3/δ; ω(N) and the exponents are `O(L)`);
   * k together with (d,h) determines y, and there are `L^{O(1)}=Y^{o(1)}` choices of (d,h).

   In total `Y^{1−ε+o(1)}` y are deleted, which is `o(Y/l^22)`. ✔
3. **Third quantity, `a₀v₀z`.** For Type I, `k|v₀+pa₀z²` (§5.3): multiply by v, use `4x≡p`, and cancel `(a,v)` since
   `(k,x)=1`. For Type II, `k|p(v+az²)` and hence `k|v₀+a₀z²`. Both are positive and `≤p³`. The triple count is as in
   item 2. ✔
4. **Deletions do not hit the exhibited lift.** The exhibited lift has `G=x/d, a=d, v=1, z=y`. All three quantities are
   `≥dy>Y^{1−ε}`, so the deletion never removes a y because of its own exhibited lift. ✔ In fact (10) holds for *every*
   lift at level k, not just the cheaper ones (optional strengthening).
5. **Pairwise products.** Q divides one of G, a, v, so the complementary product is `≤x/Q=M`. Also `a₀v₀≤av`, so
   `min(Ga,Gv,a₀v₀)≤M`, and a cheaper lift has `z>Y^{1−ε}/M`. ✔
6. **The Type II minimum is exactly y when `M≤Y^δ`.**
   * (8) holds by §5.2: the primes `≤Y^δ` of x are d and the markers, all with `(·/f)=1`.
   * 2, 3, 5, h, t and f do not divide x (the 5 case is covered by the `3<r` exclusion).
   * f∤G since `f|k` and `(k,x)=1`.
   * Type II forces `(G/f)=(−p/f)=−1`. So `G≤M≤Y^δ` is impossible.
   * Hence `Q|G`, otherwise `G|x/Q^{v_Q(x)}` and `G≤M`. So `av≤M`, which is the second range of (6).
   * The §5.3 Type II conic `jdy²−2ha₀z²=2hv₀−j` then gives the minimum y, with equality only at `a₀=d, v₀=1`. I
     re-derived the conic, `a₀|pj+v₀`, `a₀≤jk≤Y⁴`, and the zero-RHS case `dv₀y²=a₀z²` (which gives `z=y` since `y∤x`). ✔
   * Note that `M≤Y^δ` forces `Q‖x`, since `Q²|x` would give `M≥√x`.
7. **Type I has `Q|a` when `M≤Y^δ`.**
   * If `Q|G`, then `av≤M`. This is range 2, where Type I is excluded by the f-symbol: `(Ga²/f)=(xa₀v₀/f)=−1`, whereas
     Type I forces `(G/f)=+1`. ✔
   * If `Q|v`, then `Ga≤M≤Y^δ`, which is range 1. The Type I conic `jdy²−8hGu²=2h−j` applies. Here `j≤Y^{1−2ε+o(1)}`,
     `G|pj+1`, and the RHS is nonzero by parity. ✔
   * So `Q|a`, the lift credits Q, and also `Gv≤M`, giving `z>Y^{1−ε−δ}`. ✔
8. **Labels.** "PROVED relative to §5, not a prime-factor assertion for x" is correct. No new external input is used: the
   divisor count and norm count are already in §5's list.

## 3. Challenges and scope (the substantive points)

* **The consequence is vacuous on typical arrivals.** x is about p/4, so typically `P⁺(x)=x^{Θ(1)}` and
  `M=x^{Θ(1)}≫Y`. Then `Y^{1−ε}/M<1`. The bound `min(y,Y^{1−ε}/M)` says anything only if `M<Y^{1−ε}`. The note's
  disclaimer ("Nothing forces … `M≤Y^δ`") is correct but too narrow. **No arrival with `M<Y^{1−ε}` is supplied either.**
* **Why that event is out of reach (Assessment).** `M≤Y` means `x=S·Q` with `S≤Y` and Q prime. Since
  `x∈[p/4,p/4+O(Y³)]`, Q lies in a window of length `≤Y³=p^{o(1)}` near `p/(4S)`. The union over S has total length
  `p^{o(1)}`. GRH only gives primes in intervals of length `√N log²N`. Known results on large prime factors in short
  intervals are far from `P⁺≥N^{1−o(1)}` at length `N^{o(1)}`. On top of that, x is constrained to the sieved quadratic
  arrival family in a prime y. So the hypothesis of the §6 corollary is a short-interval prime event that is beyond
  GRH-scale tools, not a gap a sieve can close.
* **Heuristically not falsified.** The chance that a sieved x has prime rough part is about `V/L`. There are `Y/l^22`
  arrivals, and `Y=L^{10^{11}w}`, so one expects very many arrivals with `M≤Y^δ`. §6 is a correct structural statement
  about a heuristically abundant but unprovable sub-population.
* **Even on that event the middle minimum is not obtained.** Cheaper Type I lifts crediting Q with
  `z∈(Y^{1−ε}/M, y)` are not excluded. The note says so ("This would not itself pay x …"). ✔ So CUT §5's minimizer
  premise is still not met, the same point as Fix 1 of the earlier review.
* **Falsifiers.** §6 adds no new prediction at a fixed p, so the F1–F4 screens are unaffected.

## 4. Independent replay

I wrote a toy brute-force check in a `mktemp -d` scratch directory (sympy, `ulimit -v 2000000`, `timeout 45`, one
process, about 10 s).

* Range: the first 40 primes `1000<p<60000` with `p mod 840 ∈ {1,121,169,289,361,529}`; all `k≡3 mod 4` with `k<400`;
  every `G|x`, both T, and `u<3k` with `k|T+4Gu²`. That is 116,724 lifts.
* Checked: `(z,v)=1`; `k|4Gv²+p²z²` and `k|v₀+pa₀z²` (I); `k|4Gv²+pz²` and `k|v₀+a₀z²` (II).
* For every prime `f|k` with `f≡1 mod 4` and `(p/f)=−1` (23,928 checks), also checked: `(G/f)=+1` for I and `−1` for
  II, and `(Ga²/f)=(xa₀v₀/f)`.
* **Result: 0 failures.**

**Not checked:**
* §§2, 3 and 5.2 sieve constants and the GRH remainder sums;
* the Kneser step in §3 (covered by the earlier review);
* the real-quadratic norm-count lemma, beyond its sketch;
* the `h²` lift deletion in §5.2;
* the marker-pool reciprocal mass and the `∑R₁²` bound in §5.2.

## 5. Required fixes

1. **§6, last paragraph.** Widen "Nothing forces the existence of even one arrival with `M≤Y^δ`" to `M<Y^{1−ε}`. That is
   the threshold below which the displayed bound exceeds 1. Add that typical arrivals have `M=x^{Θ(1)}`, so the bound is
   vacuous for them. Add, labelled Assessment, that the needed event is a prime-in-a-`p^{o(1)}`-window event, beyond
   GRH-scale tools.
2. **§0 Result (§6).** State (10) itself, `z·min(Ga,Gv,a₀v₀)>Y^{1−ε}`. Then state the conditional corollary: Type II
   minimum exactly y and every cheaper Type I lift has `Q|a`, when `M≤Y^δ`. Add "vacuous unless `M<Y^{1−ε}`; no such
   arrival is supplied".
3. **§0 Review.** It still says "none". Cite `data/z133/xreview/REVIEW_BUNDLE_OPUS.md` (§§1–4) and this file (§6).
   Mark §5 as "cross-review owed".
4. **Carry-over.** Fixes 1–6 of `REVIEW_BUNDLE_OPUS.md` are not yet applied at c8ed66df6. Fix 1 in particular: the Scope
   phrase "permits CUT §5's absolute collision bound to work on real arrivals" is still present.
5. **Minor, §6.** In "Use (9) on these integers", point to the §5.3 divisor-count paragraph, which is what is actually
   used. Optionally, state (10) for every lift at level k.

Triage: **NULL**. STATUS delta: none. No master-file quote is affected.
