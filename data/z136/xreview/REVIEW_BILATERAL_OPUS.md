# REVIEW_BILATERAL_OPUS — hostile cross-lab review of z136 BILATERAL at `0a84d013d`

Reviewer: Opus (Claude), the other lab from the Astra author. Object: `git show 0a84d013d:notes/z136/BILATERAL.md` (95 lines, §§0–3). `fe0055107..0a84d013d` adds no lane scripts or data for BILATERAL. Everything else in that range is z135/z136 review files and master edits, which I did not review. Context: PORCH at `48ff1204b` (§§0–2), its Opus review, WEDGE §§0–3 (§4 only as far as BILATERAL cites it), a skim of LADDER §6 and CAP_ZERO §6, and the FRONTIER z135 root-supply line (l.1604).

**Verdict: ACCEPT-WITH-FIXES (minor; presentation and quantifiers, no mathematical error found).** No CLAIMED proof of ES and no major flaw. Triage BARRIER-SCOPED is right. STATUS delta: none, which is right.

## 1. Line-by-line hand checks (all pass)

**Equivalence: one-sided word ⇔ one integral root with rational reserve.**
* (⇐) Let `M=e/f`, with `ref|N`. Then `r²f|N²` because `(rf)²|N²`, and `e|N`. Both still hold after reduction. The root congruence gives `w≡−1`; units hold because `4N−pR=1`.
* (⇒) Put `r=U/(U,N)`. Then `f=U/r²=(U,N)²/U` is integral: at each prime `a≤2n` gives `a≤2·min(a,n)`. Also `fr=(U,N)` and `f|U`, so `(e,f)=1`. Since `(U,V)=1`, `V·(U,N)|N`, which gives `efr|N`. Finally `r=1 ⇔ U|N ⇔` payment. ✓

**Forward elimination (3).** From `4Defr=pR+1` and `Rt=e+fr²`, `fr(4Det−pr)=pe+t`. I re-derived `Ce=pt+fu²` and `Cr=pu+4Dt²` by eliminating r and e respectively. Hence `C>0`, `C≡3 (4)`, `T=(p²+C)/4`, `k|T³` (with `T³/k=D²ft³`), and `k/T=fu²/t`. I expanded `C²(e+fr²)/t` and got exactly `K+K′+2p³+3Cp`, using `fu²(C+p²)=4Df²tu³`. `w+1=Rt/e=RCT/(pT+k)` ✓. Both identities (4) ✓.

**The p-factor check.**
* `p|t ⇔ p|u` follows from `fru=pe+t`.
* If `p|t`, then `(−ef/p)=1`, so `(ef/p)=1`. But `(ef/R)=−1`, since −ef is a square mod `R≡3 (4)`.
* For odd `l|N`, `(l/R)=(−R/l)=(p/l)=(l/p)` by Jacobi reciprocity. For `l=2`, `R≡−p⁻¹ (8)` gives `(2/R)=(2/p)`.
* This is a contradiction, so `p∤t`, hence `p∤u`, hence `p∤C`. ✓

The aside `(t,efr)=1` is also true (`q|t,e` forces `q|fr²` against `(e,fr)=1`), but nothing uses it.

**Converse.**
* Slot allocation: j slots of weight 0–3 give every exponent from 0 to 3j. ✓
* `(C,2T)=1`, because a common prime divides `4T−C=p²`. ✓
* `t(p³+4k)≡p²(pt+fu²) (mod C)` gives `C|pt+fu²`. Multiplying by `fu` gives `C|pu+4Dt²`, using `(fu,C)=1`. ✓
* I re-derived `fru=pe+t`, `4Det=pr+u` and `p(e+fr²)=t(4Defr−1)` symbolically. Then `p∤T` gives integral R, `R≡3 (4)` and `N=Defr`. ✓

The reformulation "`k/T≡−p mod C` with exponents in `[−v,2v]`" is correct.

**§2 ceiling.**
* Sign: every prime of T is a Jacobi square at C. For odd q, `(q/C)=(−C/q)=(p²/q)`. For `2|T`, `C≡7 (8)`.
* So `(k/C)=1` and `4k≡−p³` give `(p/C)=−1=(C/p)`, hence `C≥ℓ`. ✓
* `C≥4p³`: `K≡K′≡−p³ (mod C)` gives both `≥C−p³`. By convexity the bound is `R≤1.576` at p=5, and it is smaller for larger p. That is below 3. ✓
* `p²<C<4p³`: `R≪C≪p³`. `C≤p²`: `R≤((p²+C)³/4+4+2p³+3Cp)/C²≤2p⁶/C²+O(p³)`. The combined bound `≪p⁶/ℓ²` needs `ℓ≪p^{3/2}`, which is trivial. ✓

**Rigidity (5).**
* `AR=(p²+C)³+m(m+2p³+3Cp)` ✓.
* The bound `A≪p⁶/R≤p^{0.1}` is not circular: use `C≤p²` and `m≤(p²+C)^{3/2}` first. ✓
* Then `C≤√(A/4)`, `m≤A/121`, and `0<A−p⁶/R≪p^{4.05−5.9}`, so A is the unique integer above `p⁶/R`.
* `(AR−p⁶)/(3p⁴)=C+O(p^{−0.9})`. ✓
* So `(C,m)` is determined and `k∈{m/4, (p²+C)³/(4m)}`. The word depends only on `(C,k)`, so there are at most two words. ✓

The mate identities are correct:
* `z+z′=(CR−p)/(4T)`: I used `k+4T³/k=(C²R−2p³−3Cp)/4`.
* `zz′=N/T`: the numerator collapses to `C²(pR+1)/4`.
* `ww′=R²/(zz′)−R(z+z′)/(zz′)+1=pR+1=4N`. ✓

The argument works for any `R≥p^{5+ε}` (at fixed ε<1). Scope issue: fix 1.

**Sharpness.**
* Hard classes: mod 840 every class is a square at 8, 3, 5 and 7 (I checked all six), so 2, 3, 5 and 7 are residues and `ℓ≥11`. The admissible C≡3 (4) below 11 are only 3 and 7, both excluded. With `m=4k≥4`, `A≥484`, which gives the upper limsup. ✓
* Lower example: `C=11, k=1`, `p≡6 (11)`. `6³+4=220=20·11` ✓, and `(p/11)=−1` holds automatically. The reserve is integral (`D=f=u=1, t=T`) and `N=er`.
* Two-word example: `C=23`, `p³≡−16 (23)`. Cubing is bijective since `3∤22`. `p²+23≡0 (8)` gives `T` even, and `k=4`, `k′=T³` both pass (1). ✓
* No-payment bound `R≤p²+1`: as in PORCH §2 ✓.

**§3 quantiles.** For `l≡11 (12)` the class `p³≡−4` is unique (I checked l=11, 23, 47, 59, 71, 83). `(l/p)=−1` is automatic. Then use CRT and independence for a finite list, `∑1/(l−1)=∞` (Dirichlet), and `∏(1−1/(l−1))→0`. For the converse, the uniform constant 2 in `R≤2p⁶/C²+O(p³)` makes "arbitrarily small" valid. ✓

**Screens.**
* F1: at odd squares every `l|N` has `(l/R)=+1`, contradicting `(ef/R)=−1`. Consistent with WEDGE and PORCH F1. ✓
* F2–F4: no overclaim. Coincidence worth one sentence: the smallest primes of the two §2 families are **3361** (C=11) and **2521** (C=23), both named in F4.

**Comparison with PORCH and LADDER.** The comparison is consistent. PORCH's word `Au²/(Bt²)` overdraws **both** ends: with `t>1`, `(u,Ct)=1` and `(ut,J)=1`, neither `Bt²` nor `Au²` divides `CJut`. So unbounded climbing there does not contradict this ceiling for one-sided words. The pair is a clean dichotomy: rational roots climb (LADDER §6, PORCH), integral roots are capped at `p⁶/ℓ²`. The WEDGE §1 input is exactly a one-sided word (with `r>1` odd). So BILATERAL makes WEDGE's input space finitely enumerable (`C≤p²`, `k|T³`), a useful consequence the note understates ("the switch imposes additional conditions"). The CAP_ZERO §6 distinction ("not the cap-one test") is plausible from a skim: there, `m|s³+1` with `s|p+m` is a carrier-prime packet. I did not check it in depth.

## 2. Independent replay (own code; `uv` with sympy 1.14, `ulimit -v 2e6`, `timeout 45`, one process, scratch `mktemp -d` = `/tmp/tmp.W5qQIg3U3E`)

Engine A ("image"): every `C≡3 (4)` with `C≤4p³+2000` and `p∤C`, and every `k|T³` with `C|p³+4k`. For each it asserts `C²|K+K′+2p³+3Cp`, `R≡3 (4)`, and that w from (2) satisfies `U|N²`, `V|N`, `R|U+V`.

Engine B (brute force, independent of the theory): for every `R≡3 (4)` up to Rmax, all coprime `U|N²`, `V|N` with `U≡−V (mod R)`.

| p | Rmax (brute) | max R found | words (A=B) | max R/p⁶ |
|---|---|---|---|---|
| 5 | 3000 | 643 (C=3,k=1) | 14 = 14 ✓ | 0.0412 |
| 13 | 150000 | 14003 (C=7) | 43 = 43 ✓ | 0.00290 |
| 17 | 720000 | 692695 (C=3,k=1) | 56 = 56 ✓ | 0.0287 |
| 37 | 1900000 | 368651 (C=15) | 96 = 96 ✓ | 0.000144 |

In every case Rmax exceeds the max possible R for the least admissible C, so the equivalence (2) is **completely** verified at these p, together with the ceiling itself. The largest C occurring is far below `4p³` (e.g. 19551 vs 202612 at p=37). The largest R with `C>p²` is below `p³`. Over these four p, no `(C,k)` duplicates occur ("possible duplication" is never realised).

Further checks:
* **Mate structure.** Every 2-word row among the top rows is a `k↔4T³/k` mate pair with `ww′=4N`: p=37 at R=318867 (C=23) and R=368651 (C=15). Small-R rows have many non-mate words (up to 20 at p=53), as expected: no rigidity is claimed there.
* **Hard-class examples.**
  * p=3361 (`≡1 (840)`, `≡6 (11)`), C=11, k=1: all checks pass, `U∤N`, `R>p²+1`, `N=er`, `w=r²/e`, and **`484R/p⁶=1.0000029`**.
  * p=2521, C=23: k=4 and k=T³ give the same R, distinct words and `ww′=4N`, with `8464R/p⁶=1.0000109`.
* **Top rows at p=2521.** I took C≤400. This list is complete above `A≈6.4·10⁵`, since rows with C>400 have `A≥4·401²`. The 11 largest rows have `R/p⁶≈1/A` with `A∈{4356, 8464, …, 577600}`. Each has one word or one mate pair. Max at 2521 is C=11, k=9 (`p≢6 (11)`), not 1/484.
* **Cross-check against WEDGE §3 data** (independent prior rows p=140281, 23929, 12601). (3) gives `C=21599, 2735, 59`. Every condition of (1) holds, `(C/p)=−1`, and (2) reproduces the tabulated R and `w+1` exactly.

## 3. Required fixes (by location)

1. **§0 Result and §2 "Large rows are rigid": the quantifier.** The threshold `R≥p^{5.9}` with "p sufficiently large" is nonvacuous only when `A≤p^{0.1}(1+o(1))`. Since `A≥4·9`, the theorem says nothing below `p≈36¹⁰≈3.7·10¹⁵`. On hard classes the bound is `484¹⁰≈7·10²⁶`. The C=23 two-word family satisfies the hypothesis only for `p>8464¹⁰≈1.9·10³⁹`. In particular "the two-word bound is attained" is true by Dirichlet but is **not** illustrated by 2521 (there `R=p⁶/8464<p^{5.9}`). Do one of the following:
   * state this explicitly;
   * better, restate the rigidity as "for each fixed `A₀`, for `p≥p₀(A₀)` every row with `A≤A₀`, equivalently `R≥(1+o(1))p⁶/A₀`, has ≤2 words";
   * or give an explicit effective range. The proof's error terms need roughly `A^{3/2}≪p²` and `m≪p`, and they say so.

   Also say "effective".
2. **Title, §0 and §2 sharpness: limsup, not sup.** `M(p)/p⁶>1/484` at **every** C=11 example (approach from above; 3361 gives `484M/p⁶=1+2.9·10⁻⁶`). So "exact ceiling" should not be read as `R≤p⁶/484`. Recommended, which I checked by hand but not under hostile review: on hard classes there is an exact pointwise version at every prime (the least hard prime is 1009).
   * `R(C,m)≤R(C,4)`, because `X/m+m` decreases on `[4,√X]`.
   * `R(C,4)` decreases in C on `[11,p²]`, since `d/dC[(p²+C)³/C²]<0` for `C<2p²`. Rows with `C>p²` are `≪p³`.
   * Together: `M(p)≤((p²+11)³/4+4+2p³+33p)/121`, with equality iff `p≡6 (11)`.

   State this or state limsup only.
3. **§0 Review line:** cite this review and the pin.
4. **Wording.**
   * §1 "This also shows why the marker cannot be ignored": undefined "marker". Say "why `p|t` must be excluded separately".
   * §3 F1 "odd unit square": say "odd square".
   * §1 "with possible duplication": keep or prove injectivity. No duplicates were observed at p=5, 13, 17, 37.
5. **Optional.**
   * In §2, give the explicit `R≤2p⁶/C²+O(p³)` for `C≤p²`. §3's "arbitrarily small" uses its uniformity.
   * ℓ may be replaced by the least nonresidue ≡3 (4), composites allowed.
   * Say that the hard-class limsup holds in each of the six classes separately (CRT with 11).
   * Mention that WEDGE §1 inputs are thereby finitely enumerable.

## 4. Triage and labels

BARRIER-SCOPED ✓, a no-go for one construction class: single integral roots on Y are capped at `p⁶/ℓ²` and rigid near the top. It should be **merged** into the existing FRONTIER §6 z135 "Disjoint root supply" line next to LADDER §6 and PORCH, as the integral half of a rational/integral dichotomy. It needs no separate STATUS row and no new §4 checklist line. Labels: PROVED elementary ✓; Dirichlet for infinitude ✓; fixed-modulus PNT/Chebotarev density for §3 ✓. No priority claim. The parametrisation resembles classical ES parametrisations of Mordell and Elsholtz–Tao type; keeping "no priority claim" is appropriate.

## 5. Coverage and what was not checked

* **Checked:** all of §§0–3 by hand. Equivalence (2), the ceiling and the absence of C≥4p³ rows, replayed completely at p=5, 13, 17, 37. Both §2 examples at their smallest primes. Top-row rigidity at 2521 (C≤400, complete above A≈6.4·10⁵). WEDGE §3 rows. Classes for l up to 83.
* **Not checked:**
  * rigidity in its stated range, which is numerically unreachable;
  * the injectivity of `(C,k)↦(R,w)` (never violated in the data);
  * the CAP_ZERO §6 and LADDER §6 interfaces beyond a skim;
  * the master-file edits and z135 review files in the range;
  * the PNT/density step, beyond the CRT and divergence hand-check;
  * Lean.
* Scripts are in the scratch directory only (not committed). The core is about 40 lines: the image and brute-force functions described in §2.
