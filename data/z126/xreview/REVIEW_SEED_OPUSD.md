# REVIEW D: hostile cross-lab review of z126 SEED §§8–9 and the §5 explicit threshold

Reviewer: Claude Opus (side agent z126-rseedd). Author: Astra. Pins: first read at `0d649abcc`, then re-read the
author update at **`f76dedaf9`**, which supersedes it. This verdict is for `f76dedaf9`.
Scope of this review: §8 (the transfer lemma (11), the uniqueness threshold (12)), §9 (the Type I band (13), Proposition
(14)–(15), the equality example), the new explicit threshold in §5 and its use of §8, the "Remaining gap" paragraph, and
§0's description of these sections. I did **not** re-review §§1–4, 6–7, the A–C dispositions (handled separately) or the
upstream inputs (OFFAXIS §§1,3, MINWIND §§6–7, STEER §4, Siegel). Those were taken as stated.

**Verdict: ACCEPT-WITH-FIXES.** The fixes are minor: one unstated coprimality, wording, and the missing replay of the
example. I found no mathematical error in §§8–9 or in the §5 threshold. No CLAIMED proof of ES. Triage
BARRIER-SCOPED / METHOD-CX is right, and so is "STATUS delta: none".

## 1. Hand checks, line by line

**(11) forward.** With (1), `hF=4kx²+r²` (from `4kx(x+y)=4kxnhr`). `1/W+(r²+4kx²)/(pWh)=1/W+F/(pW)=4/p`. The two
summands are coprime in every exact packet, including unreduced or unnormalized ones. `r` is odd since `4|ph+r²`. A
common prime of r and x or k would divide ph, hence be p. But `p|r` forces `p|x,y`, so `p²|ph`, contradicting `(h,r)=1`.
Integrality under `4xr|n`: `pWh/r²=pknxh/r` and `pWh/(4kx²)=pnrh/(4x)`. The ET tuple `(r²,4kx²,h,n/(4xr))` satisfies
`4abcd=a+b+pc`. ✓

**Trace.** The sum of the two p-multipliers is `nh²F/(4xr)=(F/(p+F))kn²h²`. This is MINWIND §7's direct trace `N=Y+Z`,
an intrinsic quantity, so "unnormalized convention" is an unnecessary hedge (F2). Since `F<p+F` it is strictly
smaller ✓. Hence on the §7 sets the field changes: at a surviving prime two packets in one field have the same N.

**Converse of (11).** Put `n=4xrd`, `y=nhr−x=x(4r²dh−1)`. Then `4kxy=4abcd−b=pc+a`, `(h,r)=1` from `c|a+b`, `y≥x`, and
`2knhx=8kx²rdh≥r`. So the packet is reduced. ✓

**(9).** I re-derived it: both factors negative is impossible, and the cases are `p·p` and `p²·1`. It needs
`(F,pW)=1`. §5 states this for its own packets; §8 does not. See F1: the assumption holds under (12) or (13), but the
note does not say so.

**Type II case under (12).** `F(4xea₂T−nhr)=4xea₂²−nr³` ✓. `ea₂≤2W/F<nhr/(2x)` ✓, since `4xW=nr(Fh−r²)<nrhF`. The
right side lies in `(−nr³, n²h²r²/x)`, and `n r³ ≤ n²r⁶/3` for `r≥3`, so (12) gives `|RHS|<F`. Both sides vanish, giving
`a₁/a₂=4kx²/r²` and then `4xr|n`. The ordering `a₁≥a₂` is consistent because (12) forces `4kx²>r²`. ✓

**Type I case, new (12).** `F(TU−d)=gT+U−2β` and `(FT−1)(TU−d)=n²r²(r²T−h)²` (I redid the expansion; it uses `gd=β²`).
`j>0` because `r²∤h`. `4|j` because `F≡T≡3`, `U≡−g` and `g≡d (mod 8)`. `Jm=(nrδ)²`. For `(sf(J)/p)=−1`: `(4J/F)=(−1/F)=−1`
with `(J,F)=1`. The Kronecker character of `sf(J)>0` is even with modulus dividing `4W`, and `F≡−p mod 4W`, so
`m≥sf(J)≥ℓ` ✓. New step: `U≡0` or `3 (mod 4)`, so `U≥3`, and `gT≥3`. Then `(gT−3)(U−3)≥0` gives
`Fj≤gj/3+(β−3)²/3`, i.e. `F≤g/3+(β−3)²/(12m)` ✓. The new (12) is weaker than the `0d649abcc` version, so it is a genuine
sharpening.

**§9 Proposition.** For `U≥4`, `(gT−4)(U−4)≥0` gives `F≤g/4+(β−4)²/(16ℓ)`. So `U=3`, and `U≡3 (mod 4)` forces n odd.
From `3T−d=4m`: `12mF=(β−3)²+4mg` ✓. The second part of (13) gives `m<2ℓ`, so `m=sf(J)` is a prime nonresidue ✓.
(15): `12δ=h(β−3)+4mr²` and `hF−r²=(β−3)δ/m`, using `hg=βr²` ✓. For prime m, `J|W²` is equivalent to `δ²|m(kx)²`, to
`δ|kx`, and to `4mx|β−3` ✓.
Converse: n odd gives `d≡1 (mod 4)`, so `T≡3`, δ is a positive integer and J is integral. The identities hold because
`F(3T−d)=gT+3−2β` is just the definition of m. Both numerators vanish mod F, and the third denominator is a p-unit
because `m<p` and `p∤kx` ✓. Uniqueness follows because F determines `U=3`, m, T and J ✓. In the `x=1` remark, `ℓ≥3`
already suffices (m is an odd prime dividing β−3, and `β≡3 (4)`); `ℓ>3` is harmless.

**§5 explicit threshold.** `F≥4k/h` at both ends. The right side of (12) at `x=b` is at most
`max{(q+1)², ((q+1)²+(q+1)⁴)r⁴/h²}`, using `nhr=q+1` and `ℓ≥2`. Both are below `4k/h` when `k>(q+1)⁴r⁴/h`; the first
uses `q+1≥2hr`. Since `4b r∤n` (`n≡2 (4)`), §8 excludes both options ✓. The first-exchange bound
`knbr′≥4h(kn)²−knr>p²h/(4r²)−p>2p²` holds for `h≥8r²+1`, `p>4r²` ✓. Singleness: §2 gives `h>4K(jn)²=4kn²≥4k>h`, a
contradiction ✓.

## 2. Replays

Each script was run under `ulimit -v 2000000` with `timeout 90` (each finished in under about 60 s), using
`uv run --offline --no-project --with sympy` from a mktemp scratch directory. None of them were committed.

* **§9 equality example: all listed numbers reproduced.** v, T, δ, k, F and p are as stated. `p≡169 (840)`, p is
  prime, and (1) holds. `(r,pkxy)=1` and the packet is reduced. `ℓ=17`. Equality `F=g/3+(β−3)²/(12ℓ)` holds exactly,
  (13) holds, and `F>n²h²r²`. The factorization of `p−1` is as stated and Lucas with base 17 passes. The primes
  2,…,13 are residues and 17 is not. The constructed Type I triple satisfies `4/p` exactly.
  **Exhaustive check:** I enumerated all 2,460,375 divisors of `(pW)²`. There is exactly **one** completion at W, of
  Type I, and no Type II. This confirms uniqueness and confirms that strict inequality in (12) is needed.
* **Review B counterexample** `(3,79,7109,48953,136,30)`: the parameters, `W=12240`, `F=7` and the triple all check out.
* **Random packets.** These are exact (1), mostly unreduced or unnormalized. There were 4 seeds at `0d649abcc`'s
  (12), and 3 seeds × 700 trials at `f76dedaf9`'s (12) and (13), with p up to about 10¹³. Every ES completion at W was
  enumerated by divisors of `(pW)²`.
  * At the old (12): 405 cases met the threshold and 0 violated it.
  * At the new (12): 858 cases, 333 of them paying via (11). In every one the completion set was exactly the (11)
    prediction, with no Type I.
  * At (13): 886 cases. The Type I count matched (14) in every one.
* **Constructed Type I landings** (§9 recipe, small n,r,h,x; 2 seeds). 518 were built and all are valid ES triples.
  None satisfies (12), as the Lemma requires. For the 179 that satisfy (13), exhaustive enumeration gives exactly one
  Type I completion, plus Type II iff `4xr|n`, as predicted.
* **3361 census:** there are exactly two Type II triples, `(841,974690,28266010)` with legs {1,29} and
  `(850,84025,571370)` with legs {5,34}. They are **all** of them, not just "known", so no (11)-type transfer exists
  at 3361.

## 3. Required fixes

* **F1 (§8 proof, start of the uniqueness part).** State `(F,pW)=1`; (9) needs it. Under either (12) or (13) it holds.
  We have `p∤k,r,x` in any exact packet. If `p|n`, then `F<4W≤nr(ph+r²)`, while (13)/(12) require
  `F>(n²r⁴h−4)²/(24ℓ)≥n⁴r⁸h²/(96p)`, which is impossible for `n≥p`, `r≥3`. One sentence suffices.
* **F2 (§0, §8, Remaining gap: wording).** Change "beyond (12)" to "in the range (12)" or "under (12)"; it currently
  reads as "outside". Replace "(in the unnormalized convention on the right)" with "MINWIND §7's direct trace `N=Y+Z`".
* **F3 (§9 example, Remaining gap).** Either commit a replay script (e.g. `scripts/z126_seed_s9.py`) or mark the
  example CERTIFIED by hand arithmetic, naming the engine. Change "the two known Type II triples at 3361" to "the only
  two Type II triples at 3361 (complete census)". Add a script pointer if one is committed.
* **F4 (§0 Review line).** Add this review: it covers §§8–9 and §5's threshold, with the coverage listed in §2 here.
* Optional: in §9, `ℓ>3` → `ℓ≥3`.

## 4. Debate and challenge

* **Substance.** (11) is literally ET Type II restricted to an odd-square leg `>1` and a leg divisible by 4; the
  "positive transfer" is a re-encoding. The real content is the rigidity: under (12) the *only* completion at W is
  (11), and in the band (13) the only Type I option is the one-candidate test (14). That content is correct but heavily
  scoped. (12) needs `F≳n⁴r⁸h²/ℓ`, i.e. `k≈p` with small n,h,r. Nothing here produces a packet or forces (14) at a
  prescribed prime, and the note says so.
* **Sharpness.** Only the second branch of (12) is shown to be attained, and only for one shape (`n` odd, `U=3`,
  `m=ℓ`). The first branch, `n²h²r²/x`, is not claimed sharp. That is fine as written.
* **The 3361 falsifier** is stronger than stated: the census is complete (F3).
* **Falsifier screens F1–F4:** no new exposure. The new parity remark (choose `q≡4hr²−1 mod 8hr²` so that d is odd) is
  correct: `t=(q+1)/(4hr²)` is odd.
* **Triage:** BARRIER-SCOPED / METHOD-CX, with at most one merged FRONTIER §6 line. Nothing for STATUS.

## 5. Not checked

* §§1–4, 6–7 and their changes in `f76dedaf9`.
* The analytic inputs and the density statements.
* The asymptotic constants.
* §8's "planted together" paragraph beyond its asymptotic size check (`q=p^{o(1)}`, `k=p^{1+o(1)}` makes (12) hold).
  I did not re-verify its interaction with §6's growing prefix, or the reduction properties of OFFAXIS that it uses.
