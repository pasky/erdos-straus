# Hostile cross-lab review E of z128 DEFECT at `3f049a168`

Reviewer: Claude Opus (independent hostile review of Astra-authored work). Object: `git show 3f049a168:notes/z128/DEFECT.md`,
with the diff `0d875105d..3f049a168` (commits `f09cd37a7` §4 addendum, `3f049a168` unit-support fix in §3). The diff
touches only the note: there are no lane scripts or data to replay.

**Verdict: ACCEPT-WITH-FIXES.** I found no substantive error in §§1–4. Every algebraic identity, sign, gcd claim and size
comparison I could test is exact on toy data, and the §3 analytic bookkeeping is consistent at the level of exponents.
The fixes below concern scope and wording in §0/§4, symbol clashes, and one inconsistent gcd requirement. **No CLAIMED
proof of ES.** The note does not claim one, and nothing in it implies one. Triage NULL and STATUS delta none: agreed.

## 1. Coverage

**Hand-checked line by line (exact algebra):**
* §1:
  * the integrality of q, C and t, including that `q≡3 mod 4` follows from `kq≡1 mod 4`;
  * `(Gd,k)=1`, which holds because a common prime would divide p;
  * the supply claims. If `k≡−p mod 4Gd` then `(G/k)=(p/G)=1` by reciprocity, `(−pG/k)=(−1)(−1)(1)=1`, and `Gd|X`.
    The "at least half of G" count for the rich start also holds, as does the orientation of `h₀`.
* §2:
  * identity (3) and the fact that its numerator is reduced (a prime dividing h and t would divide I);
  * `I′` integral from `4Gdh≡1 mod m`;
  * `k′=4GdhI′−p=(p+4G(dhb)²)/m` and `k′≡3 mod 4`;
  * identity (4), reduced since `(b,G)=1` and `(b,I′)|p`;
  * the exact credit `gcd(dhb,dhI′)=dh`;
  * `b/h<8Gd·e^{−.001J}≤e^{−.0008J}`;
  * `w=dh²` (from `kw=dh²(4GdI−p)=dh²k`), the v-window, `4mw<r≤8mw`, `m|Q`, `w′=dhb²`, `r′=4w′−m>0`,
    `r′/r<b²/(mh)`, and `r′≡1 mod 4`;
  * the signs. `χ(q)=χ(G)χ(k)=−1`. For `χ(m)=−1` I used Jacobi reciprocity with `m≡−1 mod 4G`; this gives `(G/m)=1`
    and `(−1/m)=−1`, after checking `(b,m)=1`;
  * the d=1 equivalence with the RETUNE §4 test (`h` is a unit mod m);
  * the b=1 replacement `r′=4Gdh−m=1`;
  * the match with REM (1) reset arithmetic: `z=SW=Gdh·dhb²`, `U=S`, `V=W`, `4z≡−p mod m`.
* §4:
  * `kQ=4p+h²`, `4kH=4p+h²+k`, `Q=4H−1`, `H≡h₀ mod k`, and the Hensel lift (two roots mod k²);
  * that `I=(k+h²)/4` is an odd integer (`k≡3`, `h²≡1 mod 8`), `QI=p+Hh²` and `k_mid=4HI−p≡3 mod 4`;
  * all three rows and their reduced numerators. Row 1 is reduced iff `(H,X)=1`; rows 2 and 3 are always reduced;
  * credits H and h;
  * the gcd mechanics:
    * `4kH≡h²−3k mod X`, so a prime of X divides H iff `h²≡3k mod l`;
    * a prime dividing both H and h divides `4p+k`;
    * a prime dividing both H and m divides `64p+1+16k`, via `16h²≡1 mod m`;
    * `gcd(X,4p+k)|3`, using `4X=p+k`.
  * the REM middle site `q=k, s=(k+1)/4, t=1, u=H, v=1`. Here `w=kH−p=I` and `r=4w−k=h²=kQ−4p`. The rebound `m|4Hv−1`
    has `r_v=v(k+h²)−k`, and the successor site is the one from §2.
* §3, at the level of exponents:
  * `m=p^{.1+o(1)}` and `(L^{−9})^J=p^{−.045}`;
  * the error `A·p^{−.045}≤p^{−.024}` relative to 1, with A ≤ p^.021;
  * the unit-support fix: when A has unexcluded prime factors, the principal mean is below 1 and the bound is an upper bound
    only. This is correctly used for the PM step, and for repeats with M excluded;
  * the δ_l densities from `φ(Ma)/φ(M)` (l|M iff l|4Gd, since `(k,X)=1`);
  * Bonferroni at `100 log L`, with moduli `exp(O(log²L))`;
  * the large-l count, which gives `p^{−.005+o(1)}` in total;
  * `J!(log L/Y)^J=p^{−.095+o(1)}`;
  * the Fourier coefficient as a product of cosines, by CRT;
  * independence of the retained inverses modulo P, by the uniformity of `m/P` on units;
  * `E|cos|≤√(1/2−1/(2(r−1)))`, and that fewer than `.005J/(20 log L)=o(J)` retained primes divide j;
  * the mean `2^{−J/16+o(J)}≤e^{−.04J}`;
  * Markov and the union bound give `e^{−.015J}=o(1/log L)`;
  * the Erdős–Turán discrepancy `O(e^{−.005J})`, against a window `≥e^{−.0011J}`.

  The same bookkeeping holds in §4 with `M=8k²`, two deleted classes per prime and a small-prime product `≫(log L)^{−2}`.

**Independent replay** (`uv`, one process, `ulimit -v 2000000`, under 90 s, scratch directory `mktemp -d`; scripts not
committed, as the brief asks):
* **§4 two-step.** I took 12 primes `p≡1 (8)` near 10^9, 10^11, 10^13 and 10^15, with 2–3 primes `k≡3 (8)`, `χ(k)=−1`,
  k ≤ 139 for each, giving 24 (p,k) pairs. For each I used both h₀ and both lifts, and every odd h in the class mod 2k² up
  to `min(p^.45, 60 terms per class)`. This gives 3,329 values of h, including **larger middle sizes up to p^.45**. Of
  these, 728 have m=4h−1 squarefree with all primes split. For those I enumerated **all** 2^ω roots b and ran every check
  listed above with exact `Fraction` identities: 104,020 checks.
  * Zero failures, except the asymptotic-only inequality `r′<r_v`, which fails in 179 cases.
  * All 179 have `b/h∈[1.03,1.99]`. The drop holds in every case with `b≤h`, which is the theorem's regime (`b/h→0`).
  * The gcd predictions hold as equivalences for (H,X) and (H,h). The (H,m) condition holds as an implication.
* **§2 general.** I took 3 primes near 10^11, G ∈ {1,…} with χ(G)=1 (4 per p), and d ∈ {1,3,7}. For the k's I used the §1
  supply `k≡−p mod 4Gd`, prime, with χ(k)=−1; this gives 72 starts. That yields 867 lifts h with `(h,X)=(m,X)=1` and m
  squarefree and split, and 2,984 pairs (h,b) with `b=1+N[(z−1)/N]_m`. All 47,499 checks pass. The §1 supply claims
  `(G/k)=1`, `root exists` and `Gd|X` hold at every start.
* **Worked example (illustration only, not asymptotic: k=3 is not ≍L^10).** Take `p=1000000000000241`, k=3, h₀=1, h=11.
  Then `H=333333333333424`, `Q=1333333333333695`, `I=31`, `m=43`, `b=2` and `I₃=23255813953495`.
  * `k_mid/(ph²/k)=1.0000` and `H/(p/k)=1.000000`.
  * The middle site has `(w,r)=(31,121)`, the rebound has `v=57, r_v=7065`, and the successor has `(w′,r′)=(44,133)`.
  * The drop is strict and all three sites satisfy `p>16max(w,r)²`.

**Not checked:**
* the GRH smooth-sum constants and the uniformity of the explicit formula in conductor;
* the Erdős–Turán constant;
* REM §4's activation theorem itself;
* the RETUNE/BANK statements beyond notation and §1/§4 definitions;
* the claim "fixed-product floor by REM (3)";
* the comparison with z90 JOINT §18, and priority;
* the `exp(O(log²L))` sieve bound in "Limit", beyond its exponents;
* the F-screen controls at 131, 241, 3361 and 4545;
* anything in the asymptotic regime. That regime is numerically vacuous: J≥1 needs L≳1500, and the b-window
  `e^{−.001J}<1/2` needs J≳700.

## 2. Substance: debate of the sharpest claims

1. **The "strict signed REM product-divisor step" (§0, §2).** This holds. m divides the old opposite diagonal Q, and the
   successor is exactly a REM (1) reset (`S=Gdh, T=1, B=1, W=w′`, `R=r′≡1 mod 4`). `r′<r` holds, and both sites meet REM
   §4 (11) together with the compulsion bound `p>16w²`.
   * Caveat: the successor fails REM's §§1–3 site test `2W<m`, since `w′≈dh·m²e^{−.002J}≫m`. The §4 middle site also
     fails `2w<q`, since `w≈h²/4≫k`.
   * REM §4 explicitly drops `2w<q`, so activation stands. However, **none** of REM §§1–3 (sorting by (2) aside,
     compulsory prefixes, the chain results) is available at these sites. The note never claims them, but should say so.
2. **The gain is modest.** Without §3, any split squarefree `m=4Gdh−1` already gives `b<m≈4Gdh`, so the trivial bound is
   `b/h<4Gd`. All of §3 buys a factor `e^{−cL/log L}`. This is honestly framed as no decrease below RETUNE's minimum.
   Triage NULL is right.
3. **What §4 really is.** The two "transfers" are reverse-engineered: h is chosen first, and then H is determined. The
   first row is far from a compact BANK start. Its cost is `H∼p/k`, so `Gu²=H²≫p` and BANK §8's positive floor (quoted in
   §2) does not apply.
   * The credit sequence is `1→H→h`, so the credit **drops** from about p/k to about p^.1 in the second change (H is
     released). The middle paid slot `x=HI≈ph²/(4k)` exceeds p.
   * §4's body says most of this ("deliberately huge", "released"), but the §0 addendum does not say `H∼p/k` or that the
     credit falls. A reader of §0 alone could take "two successive full transfers" as a two-step chain from a BANK start.
4. **The (H,h)=1 requirement is unexplained and asymmetric.** Under RETUNE §1's definition, the middle row's credit is H
   and its exact cost is h whether or not `(H,h)=1`, and row 2 is reduced since `(h,I)=1` anyway.
   * The only role of `(H,h)=1` is RETUNE's construction convention `(h,x)=1`, which keeps the unpaid support out of the
     paid slots.
   * Yet the last row (and §2) explicitly allows `gcd(b,h)>1` ("even if h and b have common factors"), so primes of b can
     sit in the paid slot `X′=GdhI′`.
   * Either drop `(H,h)=1` or state that it is imposed only for RETUNE's disjoint-support convention, which the last
     step does not get.
5. **Orientation of h₀ in §4.** It is unspecified. If `k|4h₀−1` then `k|Q`. This is harmless, since §4 conditions on the
   m-class modulo 8k² and not on `4h₀−1`, but a reader comparing with (1) will stumble.
6. **§3 after the `3f049a168` fix.** It is correct. The PM step's retained primes are not excluded, so only the upper bound
   `(1+o(1))/φ(PM)` holds, and that is all the cosine average needs (a nonnegative integrand; nondistinct tuples are set to
   zero, so `m/P` is a unit mod PM). The M-class lower bound needs M on excluded primes, which holds.
7. **Activation versus middle size.** The §4 arithmetic is exact for any h (I tested up to p^.45). REM activation of the
   rebound, however, needs `16(8h³)²<p`, i.e. `h≲p^{1/6}/3`. In the toy runs every activated case had
   `h≤p^{1/6}/3`, and activation never held above that. `H∼p/k` needs `h²=o(p)`, and `k_mid>p` iff about `h²>k`.
   * The note's `h=p^{.1+o(1)}` is inside all these limits. The `≤p^{.3+o(1)}` claims are right.
   * The note should state the h-range of the REM statement, since §4 calls the whole construction "the two transfers"
     with no size qualifier there.

## 3. Required fixes (by location)

1. **§0 Addendum:** add "first cost `H∼p/k` (not a compact BANK root; BANK §8's floor does not apply); the credit falls
   `H→h`; the middle paid slot exceeds p."
2. **§2, last paragraph, and §4 "Where this touches REM":** state that the successor (and the §4 middle/rebound sites)
   fail REM's §§1–3 condition `2w<q`. Only REM §4 activation and compulsion are used; no §§1–3 chain or prefix
   statements are claimed.
3. **§4 "Simultaneous choices":** justify or drop `(H,h)=1` (item 4 above), and say explicitly that `gcd(b,h)` is
   uncontrolled in the last step.
4. **§4, second paragraph:** say the orientation of h₀ is irrelevant (or impose `k∤4h₀−1`).
5. **§4 REM paragraph:** state that REM activation needs `h≤p^{1/6−ε}`, which holds at `h=p^{.1+o(1)}`. The §4 arithmetic
   itself is size-free.
6. **Form:**
   * fix the symbol clashes: `a` (⌊J/8⌋ against squarefree a), `r` (prime of m against REM defect), `I` (`X/(Gd)` against
     `(k+h²)/4`), and h, whose role changes between §§1–3 and §4;
   * expand the opaque phrases "tied test in the new inventory", "rich denominator", "two old integral denominators",
     "fixed-product floor" (give REM's equation), and the exp(√(L log L)) reference (cite RETUNE (5)/W);
   * add a numerical-vacuity sentence, in the style of REM §2.
7. **Review line:** update from "none" after the reviews are collected.
8. **Links:** `RETUNE.md` is absent from the DEFECT branch's tree at `3f049a168` (it is on main). Rebase before merge so
   the links resolve.

## 4. Triage

NULL (positive construction only, no STATUS change). STATUS delta: none. A WAVES line at most. Nothing here is
BARRIER-class or a RECORD.
