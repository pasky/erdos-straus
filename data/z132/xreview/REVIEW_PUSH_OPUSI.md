# Hostile Opus review I of PUSH §1 correction at 1a8d3708c

Scope: Opus 5.6 re-audit of `notes/z132/PUSH.md` at `1a8d3708c`. I read `git diff da8854de0..1a8d3708c`, which
changes only `notes/z132/PUSH.md` (+5/−2, §1 proof) and touches no scripts or data, and then the whole §1 (setup, (1), the
W₁/W₂ definitions, the Lemma, its proof and the parametrization (3)) line by line. I compared it with the earlier §1
findings: REVIEW_PUSH_OPUS §1 fix 1 (with its regime A2), REVIEW_PUSH_OPUSB F1 and REVIEW_PUSH_OPUSC F2. All three
report the same gap ("old A/B concern"): in II the large-v bound was `4C²W²y⁶`, and (2) does not control it when
`W=W₁<W₂`, `y>2GW₁`.

**Verdict: ACCEPT** for the §1 correction. The fix is exactly the repair the three reviews proposed. The §1 Lemma is now
proved in its stated generality, and the label "§1 PROVED, elementary" is justified. Below are one form fix and a few
optional wording items. Triage NULL and STATUS delta none are unchanged and agreed.

## 1. Line-by-line check of the corrected Lemma (by hand)

* Setup: `p≡1 (8)`, `k≡3 (4)` ⇒ `4|p+k`. Since `k<p` and p is prime, `(p,k)=1`. k is odd. ✓
* The exhibited II lift `F=G, u=dy`: `p+4Gd²y² ≡ p(1+dy²) ≡ 0` because `4Gd=4x≡p`. `a=(dy,d)=d`, the credit is `Gd=x`
  and the debt is y. ✓
* The W₂ lift: `s=(y,S(G))`, so `s²|G`. `F=G/s²`, `u=dsy`, `a=(dsy,ds²)=ds²` (s|y), the debt is `y/s` and the credit
  is x. ✓
* The W₁ lift (`4|d`, `d/4=gt²`): `F=g`, `u=ty` gives `1+4gt²y²=1+dy²`. `x/g=4Gt²`, so `a=t(y,4Gt)`, and since y is odd
  the debt is `y/(y,Gt)`. `S(gt²)=t` because g is squarefree. ✓
* `py²≡−4G` (multiply `1+dy²` by 4G) and `xy²≡−G` (divide by 4, k odd). ✓
* Competitors (`x=Fav`):
  * I: `v(1+4Fa²z²)=v+4xaz²≡v+paz²`, and multiplying by y² gives `y²v−4Gaz²`. ✓
  * II: `pv+4xaz²≡p(v+az²)`, and p is invertible. ✓
* The I equality case gives `dy²=4Fa²z²` ⇒ `4|d`. The squarefree part of F is g, so `F=ge²` and `eaz=ty`. Since
  `ge²a|x`, `ea | (ty,4Gt²)=t(y,Gt)`, hence `z≥W₁`. ✓
* **New I bullet.** For positive A and B, `|A−B|≥k` forces `max(A,B)≥k`. So either `v≥k/y²` or
  `a≥k/(4Gz²)≥k/(4GW²)`.
  * If `v≥k/y²`, then `Fa=x/v≤Cy²`, and `1+4Fa²z²≤1+4(Fa)²W²≤1+4C²y⁴W²`.
  * That is at most `16C²G²W⁴y⁴+4G²W²<k`, so the positive value `1+4Fa²z²<k` cannot be divisible by k. ✓
  * (The threshold `k/y²` is sharper than the old `k/(2y²)`; both work for I.)
* **New II bullet (the corrected step).** `v+az²` is positive and divisible by k, so it is ≥k. Hence `v≥k/2` or
  `az²≥k/2`, i.e. `a≥k/(2W²)`.
  * If `v≥k/2`: `Fa≤2C`, so `Fa²z²y²≤(Fa)²W²y²≤4C²W²y²`, which is at most the first term of (2) and so `<k`.
  * Multiplying the II congruence by y² gives `4Fa²z²y²−4G≡0`, hence `k | Fa²z²y²−G`.
  * `G<k` follows from `4G²W²<k` in (2). Both quantities lie in `[0,k)`, so they are equal: `y²|G`, `s=y`, `W₂=1`, and
    the claim `min=W=1` holds trivially. ✓
  * No power `y⁶` appears any more. This closes the old A/B gap for **all** W, including `W=W₁<W₂`, `y>2GW₁`.
* **Remaining cases.**
  * I gives `a≥k/(4GW²)` directly, and II gives `a≥k/(2W²)≥k/(4GW²)` (G≥1).
  * Then `Fv²=x²/(Fa²)≤x²/a²≤16C²G²W⁴`.
  * Multiplying by `Fvy²` gives I: `Fv²y⁴+4G²z²`, which is ≤ the LHS of (2) and so `<k`, which is impossible. ✓
  * II: `|Fv²y²−Gz²|<k` forces equality. Then `y²|Gz²` gives `(y/(y,z))²|G`, so `y/(y,z) | s` and `z≥(y,z)≥y/s=W₂`. ✓
* Attainment: the W₂ lift (full credit) always exists, and the W₁ lift exists when `4|d`. So the minimum is `≤W`, and the
  above gives `≥W`. "When `W=W₂` it is attained at full credit" ✓. "4∤d, (G,y)=1 ⇒ the exhibited lift minimizes" ✓
  (`W₁=∞`, `W₂=y`, under (2)). Even y ✓ (`F=d`, `u=y/2` is I with debt ≤`y/2`).
* (3), re-derived:
  * `k=4Gd−p=(py²+4G)/m` and `kh=(m+y²)d−ph=1+dy²`. `k≡3 (4)` holds automatically.
  * `m>y²` gives `pm≥py²+p>py²+4G` when `4G<p`. ✓
  * `C=(p+k)/(4k)≤p/(2k)≤m/(2y²)`. The LHS of (2) is `≲m⁴y⁴/h²` (W≤y), against `k≥py²/m`, giving `5α+2β−2γ<1`. ✓
* §2 use at k₁ (only as an interface check):
  * `d=(5p+1)/m≡2 (4)`, so `W₁=∞`.
  * `(H,G)=1`, because a prime `r|H,G` with `r∤10` would divide `20G−H²=m`.
  * So `W=W₂=H` and the old gap was never triggered there. `.62+.10<1` ✓.

## 2. Independent replay (my own script, not the lane's or the earlier reviewers')

Setup: a mktemp scratch directory (`/tmp/pushrev.jeNM/lem.py`), uv + sympy, `ulimit -v 2000000`, one process, 29 s.

* Instances were built via (3) in exactly the old-concern regime: `4|d`, `W=W₁<W₂`, `y>2GW₁`, (2) true.
  * Parameters: `G∈{1,2,3}`, `y∈{15,21,35,45}`, `y²<m<y²+400`, with `p≡1 (8)` prime from `2.7·10⁸` to `2.8·10¹⁰`.
  * Asserts: `4x=p+k`, `k≡3 (4)`, `0<k<p`, `k|1+dy²`.
* The unrestricted minimum was computed by brute force over all `F|x`, `a|x/F`, z, and both types. Using non-maximal a
  only over-counts z, so the minimum is exact.
* **Results:**
  * In 210 instances (`W₁∈{1,3,5}`) the minimum is `W` every time.
  * The new II large-v bound `4C²W²y²<k` holds in 210/210.
  * The old bound `4C²W²y⁶<k` fails in 80/210. So the replay sits inside the window where the pre-fix text was
    unjustified, and the Lemma is true there.
* Core of the script (the rest is the construction):
  ```
  for F in divisors(x): for a in divisors(x//F): for z in 1..: if (T+4*F*a*a*z*z)%k==0 → candidate (T∈{1,p})
  assert min z == min(W1,W2)
  ```

## 3. Fixes

Required (form):
1. **§0 `Review:`** still says "none". It should list REVIEW_PUSH_OPUS, OPUSB, OPUSC, OPUSE and this file (internal hostile,
   cross-model), in line with the AGENTS §0 format.

Optional (wording, §1 proof):
2. "Multiplying the congruences by `Fv`" should read "by `Fvy²`". The displayed I/II congruences need the extra y², and the
   text uses `xy²≡−G`.
3. II bullet: say where `k|Fa²z²y²−G` comes from ("multiply the II lift by y², use `py²≡−4G`, k odd"), and that `G<k`
   is by (2).
4. "In both remaining cases `a≥k/(4GW²)`": add "(in II, `a≥k/(2W²)≥k/(4GW²)`)".
5. Earlier OPUS fix 5 (even-y phrasing) is unchanged. It is acceptable as written: the exhibited lift has debt y, while
   the I lift has debt ≤y/2.

## 4. Coverage and what was not checked

* **Checked:** the full §1 at 1a8d3708c, by hand and by the brute-force replay above, plus the §2 k₁ interface to §1.
* **Not checked:** §0 Result/Scope wording, including whether the earlier scope fixes (WILD exits, top-of-chain prepend,
  RANK/TWO comparison, notation clashes) were applied; §2 supply; §3; §4 density; §§5–6. None of these changed in this
  diff.
* **Labels:** §1 PROVED, elementary ✓. Nothing in this commit touches the §§2–3 CONDITIONAL label, the falsifier table or
  the triage. No proof or disproof of ES is claimed, and none is implied.
