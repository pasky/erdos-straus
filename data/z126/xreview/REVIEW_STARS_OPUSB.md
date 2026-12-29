# REVIEW — z126 STARS §§3–5 (hostile, cross-lab: Opus 5.5 on Astra work)

Reviewed: `notes/z126/STARS.md` and `scripts/z126_stars.py` at `e666ff09fa` (diff `c284767f2..e666ff09fa`: only those
two files). Scope of this review: **§§3–5**: the enumeration's completeness, independent replay of every finite control,
scope of the controls, and the §5 positive (8)/(9) criterion and bridges. §§1–2 and the screen table are reviewed
separately. I used §1 (4) and the §2 rounding (5) only where §§3–5 use them, and checked them numerically there.

**Verdict: ACCEPT-WITH-FIXES.** Every finite assertion of §§3–5 that I tested reproduces exactly, partly through an
independently written engine (no code shared with the author's). The completeness argument of the cost-≤3 search is
correct relative to TILT §§1,4. I found no mathematical error. The required fixes concern labels and scope, plus one
missing statement and assertion in §4. Triage **METHOD-CX / BARRIER-SCOPED** and STATUS delta **none** are endorsed. No
claimed proof is present, and none is implied.

## 1. Replay of the author script

`(ulimit -v 680000; timeout 90 uv run --offline --no-project python -B scripts/z126_stars.py)` was run on a `git archive`
of `e666ff09fa` in a `mktemp -d` scratch directory. All assertions pass in 7.7 s wall time. The printed leaf counts and
word counts match the §3 table exactly: 509945/827, 573926/1076, 890377/1161, 1222048/1391, 3185053/2878. At 285121
there are 419 symmetric twos, and there are no ones at any of the five primes. The output also confirms the 12 marks and
the 10 pivots, and every `exit:` identity of the form `(4M−p)yz=pM(y+z)`.

## 2. Completeness of the enumeration, checked by hand

The search in `arms()`/`symmetric()` keeps only those paths that satisfy necessary conditions on a TILT minimum-sum
shuffle. I re-derived each condition:

* **Rectangle and update.** `(d,x,y,z)↦(2td−x,d,2ty−z,y)` on f and `(2td−y,2tx−z,d,x)` on g are TILT (2) with doubled
  digit `2t`. The start is `(1,0,0,−p)`.
* **|Δd| ≤ ⌊√p⌋.** This is TILT §4. An increase `δ≥√p` persists on a straight step (`c≥2b−a` from digit ≥2). On a mixed
  step it persists by `c≥(b²−p)/a=b+δ+(δ²−p)/a`. Since `d_L=1` this is impossible. The decreasing case follows by
  reversal. `p` is prime, so the bound is strict and `⌊√p⌋` is exact.
* **Mixed bound `d²≤p+d_prev d_new`.** This follows from minimality and the cell identity `xy−dz=p`: the swapped label
  is `(p+ac)/b`. In the code, `b` (the coordinate opposite the subtracted one) is indeed the previous shuffle label after
  a change of tape. The `lo` bound `2d−a` is vacuous, since it is equivalent to `t≥1`.
* **Mirror.** For `G=rev F` one has `E_{ij}(F,G)=E_{ji}(G,F)`, and reversal gives `E_{2r−i,2r−j}=E_{ji}`, which is a
  reflection across `i+j=2r` that fixes the antidiagonal. Of the two halves, the cheaper one, reflected, gives a
  symmetric minimum-sum shuffle. Hence the middle pair of steps is mixed with `d_{2r+1}=d_{2r−1}`, and the last-step
  bound is `d_new²≤p+d²`. The central power is `t=(x+y)/(2d)`. Both tapes' next powers equal `F_{i₀+1}`, and the f-step
  label must equal the reflected value `y`, which forces this t. The script **asserts** `paired` on every divisible
  leaf, so the check fails closed.
* **f-first.** `(rev F, F)` is again a symmetric pair, and the deduplication is up to reversal.
* **Symmetric ⇔ `F₂₁=pF₁₂`.** I checked this independently: `rev F = D F⁻¹ D` with `D=diag(1,−1)`, so `HF=(rev F)H` is
  equivalent to `tr(KF)=0` with `K=[0,1;−p,0]`.

The completeness claim is therefore sound, but it is **relative to TILT §§1,4** (rectangle positivity, the cell identity
and the minimum-sum shuffle), not unconditional. "No empirical bound on any power" is true.

## 3. Independent finite checks (reviewer code, no imports from author scripts)

| check | result |
|---|---|
| Own shuffle enumerator: explicit previous-label tracking, **both** first tapes (no f-first), **no** mirror bound, own matrix verification of `F₂₁=pF₁₂` | word sets **identical** to the author's at 88729/225289/231961/285121/704449 (r=3) and 285121 (r=2); 0 ones at all five; also 37 (r=3: 1 word), 3361 (r=1: 0) |
| TILT-free box falsifier in C (`__int128`): all `x1≤X1, x2..x5≤B, x6≤Y`, with `x7` solved linearly from `F₂₁=pF₁₂` (`b` does not depend on `x7`) | 88729 (150,10,2000): 50 solutions; 231961 and 285121 (270,8,3000): 39 and 23. **All** are in the enumerated sets, and these are exactly the enumerated words lying in the box. The coverage is partial (50/827, 39/1161, 23/1391), but the check is fully independent of TILT |
| 225289, e=19 | ends 1/23/31/79 with 8/10/6/6 words; II fails and I holds (`1+79p`) |
| 231961 closure (own code) | e=27 words exactly as stated; closure 10 words, offsets 27:2, 263:6, 499:2, ends {59,82,118,492,708,983,984,985}; all three products, and also 3 and 7, fail both types with the full divisor set; 735: no three, `1+59p≡0` |
| 231961 chain | `round(59·65)=(19,5)`, `round(35·162)=(11,3)`; the two words at 19 and the word at 11 are present; `3+13p≡0 (11)` |
| (4) identity | on 9 actual words (random symmetric threes and both bridges, both orientations) `γ=2a/q−pθ/[q(q−2uθ)]` and `p=(2u−β)(2s−γ)` hold exactly, with `θ,γ∈(0,1)` |
| K gaps | `(1/3,1/2)` is a gap, because `φ_{j≥2}(K)⊂[1/(2j),1/(2j−1)]` and `φ₁(K)⊂[1/2,1]`; the double pull-back of `(5/7,3/4)` by `y=2−1/x` is `(1/3,1/2)` |
| 704449 | the only three at 575 is the stated word; roundings 435 and 139 (g=1 both); no threes there; all three offsets fail both types; 143 pays both types |
| 285121 locked F | offset 395; no other symmetric cost-2 or cost-3 word shares the offset 395, an adjacent product or any of the 12 marks (own `turns`); no other three at the same Gauss-reduced centre (own reduction; I get (499,683,236), the same as (499,236,683)); **e=395 fails both II and I** (not stated in the note, see fix 3) |
| ES triples at 285121 (own factorisation) | 99 unordered triples; no denominator is divisible by any of the 12 marks |
| 88729 limit | own **full depth-8** cost-2 enumerator (no meet in the middle) with first powers {141,158}, both orders: **0 returns**; as a positive control the same engine finds both §5 bridges (285121: 7 returns from (231,309); 231961: 37 from (59,983)) |
| (8)/(9) converse | all 42 balanced 5+5 returns found above (36 + 6, both signs of Δ) satisfy `N=wz`, `A+z=jX`, `B+w=jY` exactly |
| (8)/(9) forward | random constructions at p ∈ {101,193,1009,3361,88729}: all 7 built pairs pass `paired` (small sample) |
| §5 table | (a,d,R)=(16,3640,37), Δ=4, j=11 and (86,1349,453), Δ=98, j=3, both by hand |

I also checked the following by hand: the algebra `R=4(evy−uv−sy)+1` and `4ad=p+eR`; `4AB=p+jR` and `4N=p+j`;
`B≡−w (mod j)`, which needs `gcd(A,j)=1` from `4AB≡p` and `p∤j`; the necessity of `R<a+d`; the monotone box bounds;
uniqueness of `(k,i)∈{(1,2),(2,1)}` at 88729, giving j=311 and 243; and that the slope bound forces 141 ↔ 158.

**Not checked:**
* ORBIT/SEAM fold semantics (the 553 folds and the absence of `|a+d|=|b−c|`); these were replayed only through the
  author's code;
* the SWITCH §2 private-gap and ESCAPE §2 pivot dictionaries, and the inference "no one-turn pair keeps such an exponent"
  beyond its arithmetic;
* §§1–2 proofs apart from (4) and the rounding (5);
* EISEN realization;
* the screen table, including the 4545 and MIN controls (only the script's 4545 asserts were replayed);
* priority.

## 4. Critique and required fixes

1. **§0 Label (required).** Replace "no independent check yet" with independent replay coverage (this file). State that
   the completeness of the cost-≤3 censuses is CERTIFIED *relative to TILT §§1,4*: rectangle positivity, the cell
   identity and the minimum-sum-shuffle bounds.
2. **§0 Result scope (required).** "closed under arbitrary end- or product-preserving symmetric changes" and "keeping
   **any turn** can isolate" are true only within the pool of **symmetric cost-≤3 words** (the global symmetric odd
   minima, plus the twos for the turn test). §1 says so, but §0 does not. A reader of §0 alone could take it to include
   symmetric words of cost ≥5 or asymmetric returns. Add "within the symmetric cost-≤3 pool".
3. **§4 (required).** State, and assert in `locked()`, that the isolated product `e=395` itself fails both (2) types (I
   verified that it does). Without this the "isolated minimum" lacks its point as a *failed* control. §5's phrase "the
   previous locked word" also presupposes it.
4. **§5 title and wording (recommended).** "Genuinely cheaper" compares an asymmetric even-sector cost 2 with the
   symmetric odd minimum 3. Say so. "Two-turn bridges" in §0 should read "cost-two (balanced 5+5) bridges".
5. **§3 (recommended).** Add one sentence saying that all five primes already pay Type II at small offsets (31, 39, 3, 7,
   7). The controls therefore test symmetric-sector methods only. The note does say this at the very end of §5 ("None of
   the tested primes…"), but it belongs next to the table.
6. **§3 (minor).** "Even testing **all** divisors" is correct, but note that (2) is the classical necessary-and-sufficient
   criterion for `e/(pM)=1/y+1/z`. That criterion is what turns a miss into "neither type at this product".

## 5. Triage

The note is a METHOD-CX / BARRIER-SCOPED control set about descent inside the symmetric sector. It is not a theorem
about ES, and its STATUS delta is none. A FRONTIER §6 line, merged by root cause, would record that the 231961 component
and the 285121 locked word defeat symmetric product, end and turn moves at cost ≤3; that the 704449 roundings fail at
both destinations; and that asymmetric cost-2 (8)/(9) bridges escape except at 88729, where no cost-2 return keeps the
starts. Wave line: independent replay complete as above.

## 6. Reviewer engine (core, for replay)

```python
# symmetric cost-r words F (2r+1 undoubled powers) with F21 == p*F12; no f-first, no mirror bound
def enum(p, r):
    s = isqrt(p); out = set(); stack = [(1, 0, 0, -p, (), (), None, None)]
    while stack:
        d, x, y, z, f, g, ps, pl = stack.pop()
        if len(f)+len(g) == 2*r:
            t, rem = divmod(x+y, 2*d)
            if rem == 0 and t > 0:
                w = f+(t,)+g[::-1]
                if sym(p, w): out.add(min(w, w[::-1]))      # sym: own 2x2 product, test F21 == p*F12
            continue
        for side in (0, 1):
            nb = x if side == 0 else y; lo, hi = max(1, d-s), d+s
            if ps is not None and ps != side: lo = max(lo, -((p-d*d)//pl))
            for t in range(max(1, -(-(lo+nb)//(2*d))), (hi+nb)//(2*d)+1):
                e = 2*t*d-nb
                stack.append((e, d, 2*t*y-z, y, f+(t,), g, 0, d) if side == 0 else
                             (e, 2*t*x-z, d, x, f, g+(t,), 1, d))
    return out
```

The cost-2 variant runs 8 steps, closes at `d=1` with both list lengths even and nonempty, appends `x/2,y/2`, verifies
`paired`, and fixes the first power on each tape. The box falsifier loops over `x1..x6` and solves
`x7=(p·b₂−c)/(2d₂)` from `P·B^{x6}=[a,b₂;c,d₂]`. All scratch work was done in `/tmp/stars_rev.*`, under ulimit, in one
process, with every script under 90 s apart from two C box runs of about 7–15 s each.
