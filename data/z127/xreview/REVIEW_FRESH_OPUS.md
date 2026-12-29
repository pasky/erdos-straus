# REVIEW — z127 `notes/z127/FRESH.md` at `a00e2e83d` (independent hostile, Opus 5.5)

Reviewer: Opus 5.5 (Claude), cross-lab, on Astra-authored work. Object: `git show a00e2e83d:notes/z127/FRESH.md`.
`git diff 446540a69..a00e2e83d` touches only that note (+245 lines). It adds no scripts or data and makes no master-file edits.

**Verdict: ACCEPT-WITH-FIXES.** Triage: **NULL**. STATUS delta: none (agreed). No CLAIMED proof. I found no flaw in
§§1–6. The fixes are about framing, label form and minor proof wording.

## 1. Coverage

**Independently replayed** (own Python, `uv`, `ulimit -v`, scratch `mktemp -d`, each under 90 s):
* **§1 example, p=583689289.** p is prime, `≡169 (840)`, `≡1 (8)`. Both `3p+2` and `2p+3` are prime, and
  `2·20735²−16619²=p`. I powered `(v+u√2)λ^5227` mod q² and `(2p+1+2√(pP))^((19045−1)/2)` mod q² by the note's rule, with
  `S=a+Pb, A=a+pb`. Every table entry matches: q=587 gives `(75042,203689,162293,39916)`, q=131 gives
  `(8967,14410,111,17030)`. Both u_j and A_m vanish mod q. VS is +1 mod 587² and −1 mod 131² (17160). The cross tests hold:
  `19V≡2S (587)` and `2V≡−19S (131)`, with e=31 and 7 and D=124295 and 3898688. Both triples sum exactly to 4/p (`Fraction`).
  VS is neither ±1 mod (587·131)². The σ values `(17/587)=+1` and `(17/131)=−1` agree with rule (3).
* **§1.1 example, 3361.** `(V,u_j,S,A_m)≡(40,22,118,88) mod 121` and VS≡1. The least h in (T) with a=1 is 9, and
  `W=2750=2·5³·11`. The set of divisor residues mod 36 is exactly the listed 13-element set. 35 is absent, so II fails for
  every divisor. `−p≡23`, `f=275`, `b=10`, `D=101`, and the triple (909, 11110, 336066390) sums to 4/3361. b=1 fails both
  rows. The least nonresidue of 3361 is 11 (checked by hand).
* **Walk slot formulas.** I checked exact integer recurrences at p = 17, 41, 73, 3361 and 583689289. For the N=2 slots
  `u_j(2u_j∓v_j)` I checked `X_{i−1}+X_{i+1}=6X_i−2p`. For the tie slots `P·A·C/2` I checked
  `X_{i−1}+X_{i+1}=(4P−2)X_i−Pp` and that the adjacent sum equals `P²A_m²`.
* **Sign algebra, all q<400.** This covers all `q≡3 (8)`, all `h≡3 (8)` with `h|q+2` and h>3, and both rows. In every case
  `(p₀/q)=−1`, `(1+p₀/q)` equals −σ (II) or σ (I), and q divides neither `3p₀+2` nor `2p₀+3`. On the used combinations with
  full-order λ, `A_{(q−1)/2}≡0` and `−p₀S_i²≡1`.
* **§4 local event.** The coset `(ε/S_i)⟨λ⁴⟩` has exactly (q+1)/4 points. I then ran 14 random lifts to actual primes p in
  the event. Each lift was tested with j≡0 (4) in one period and m=(q−1)/2. All gave `u_j≡A_m≡0`, `VS≡ε mod q²`, the cross
  test and an exact 4/p triple. There were 0 failures.

**Checked by hand, line by line.** Every identity in §1: both cross tests, the integrality of D (`e≡7 (8)`), the
denominators summing to 4/p, the p-unit claim, the ratio 2:q, the reciprocity step `(h/q)=−(−2/h)=−1`, (3), and the
exclusion of q dividing `3p+2` or `2p+3` via `h−3, 3h−4`. In §1.1 I checked (T), both rows and their converse equations, and
the reduction to §1 at b=1 for both orientations. The reduction reads `W+1=8h₀D_§1` in II and `f+p=8h₀D_§1` in I.

For §§3–6 I followed the proof architecture and redid each exponent and constant budget:
* **(5).** The `h/φ(h)≤C₀` retention, the Mertens factor 1/log K, and the `T^o(1)` Bonferroni truncation of depth
  (log log T)². The GRH error is `T^{.502+o(1)}`.
* **Order-test ranges.** For r up to T^.01 the error sum is T^.556 and the main cost T/K. In the GRH prime ideal range the
  error is √T·log T per r. The norm range gives a T^{1−2η} log-size. The middle range is (6), a sieve of dimension at most 2
  at level T^.2 with N≥T^.48, and costs ≍4η·T/log K with a constant independent of η.
* **§4.** The Frobenius `z^{q−1}=−1` and `C_i=0`, i≡1 (4), the m≡1 (4) CRT (take k≡M₀ mod 4), the quarter-coset (7) and its
  norm.
* **§5.** The neighbourhood mass is `O(ML·L²/K)=O(L⁴/L⁸)`. The union bound over B is `≤e^{.126M}`. The upper Bonferroni at
  depth 30M has tail `(e/15)^{30M}`. The relative box error is `D/√X≤X^{−1/4}` with `D≤(Y²)^{32M}`. M≍R. The index bounds
  hold.
* **§6.**
  * Semilinear lower bound ≍√δ and tail ≍δ^{3/2}.
  * The local densities δ_l: the split and inert norm-zero counts and the conic count `l−(2/l)`. Their sum is
    `(3/2)log log z`.
  * The successes are disjoint from the exclusions. The sieve overshoot of W^{3/2} is absorbed by the +10.
  * The `U_h` uniformity, the list masses `≍W/(φ(h)(B+10)log W)` against `H=c_BW/log²W`, and `∑m_r²≪H²W^{−B−8}`.

**Not checked.** I did not re-derive the analytic inputs themselves: Dedekind ERH (taken under the campaign convention
"Lean-checked, unrefereed"), Lagarias–Odlyzko constants, BV, the semilinear sieve function, and the UNROLL §11 Kummer
degree, centrality and discriminant (I checked the commutation τσ=στ only). I did not check the GEOM_LATTICE §§7,12
attribution at 3361, the TRACE (10) schedule beyond its use here, priority or literature, any Lean, or the §7 "next test"
(it is not run).

## 2. Substance: what is right, what is thin

**The proofs hold.** The §1 identities are correct, the sign selection (3) is correct, and both theorems are sound at
referee-sketch level relative to the stated inputs. I found no gap, sign error or exponent error that changes a conclusion.

**The key idea.** UNROLL §7.3 had `h=b²+2`, which forces σ=+1 and allows Type II only. FRESH's real addition over it is that
h−2 a nonsquare lets ((h−2)/q) take **either** sign. Both signs keep `(p/q)=(P/q)=−1`, so Type I also enters the elementary
odd-index tie schedule. This is correct and cleanly done (§3's independence of the sign at a prime l≥5 of odd valuation is
right).

**§4's quarter-coset is genuinely needed and handled correctly.** One j must serve all q, and the 2-part of q+1 is 4 for
every q≡3 (8). So the class j mod 4 has to agree across q, and sieving p mod q alone cannot see this. Sieving (u,v) is the
right fix.

**Critique 1 (main framing issue): the walks contribute almost nothing beyond bookkeeping.**
* In §1.1, (T) is `q | hp+a`. For **every** prime q∤p and every a with q∤a, this is solvable by h ≡ −a/p (mod q). So
  "only the q-part has to come from the walks" is vacuous. The walks *restrict* q; they supply nothing.
* "Reversing m" is the relabelling S↦−S. Both rows are the classical divisor tests on `(hp+a)/q`. The note says this in
  one sentence, but the §0 Result leads with "Reversing the tie walk transfers between types on the same unrestricted
  cofactor", which reads as a mechanism.
* The same holds in §1. Take a full-order q with `(p/q)=(P/q)=−1`. Membership on a common pair is then automatic (m=(q−1)/2,
  and some j with q|u_j), and either sign is available by orientation or by j↦j+(q+1)/2. So for a single q, the cross test
  is exactly the ET congruence p≡−2/h or p≡−h/2 (mod q).
* The only walk-specific content is the j mod 4 coherence and the CRT coprimality across many q. UNROLL R2 already says this
  ("the walks add no information to the sufficient … tests").

**Critique 2: the value of the asymptotic results is low.**
* Type II, and indeed ES, for almost all n is classical with a far smaller exceptional set (Vaughan 1970: `X exp(−c(log
  X)^{2/3})`). That is much better than §2's `X exp(−c√(log X/log log X))`.
* Many payments on one pair is a statement about this campaign's walk apparatus, not about ES.
* §6 (every small h on one pair for almost all p in 𝒫) usefully shows that the UNROLL §12 h=3 obstruction is not an
  almost-all obstruction. But nothing here addresses a prescribed p, as §7 states honestly.
* NULL is the right triage. The note's own scope statements are accurate and adequately guarded; F1–F4 are fine.

**Stress points examined and survived:**
* **(5) vs the order test.** Plain positive density of full-order primes would not give the 1/log K scale needed against
  the middle-range deletion. The note handles this correctly through the K-rough condition and a dimension-≤2 sieve.
* **The greedy failure event.** It is captured exactly by "B succeeds and the list minus N(B) fails". N(B) depends only on
  B, and the union over adaptive B is paid by `e^{.2M}`. Correct.
* **The box transfer.** The errors are *relative* per residue class, so summing over Bonferroni terms costs `X^{−1/4}e^{2M}`.
  Correct, and the same holds in §6 at `e^{3W}`.
* **§6, list primes vs exclusion primes.** The list primes q lie inside the exclusion range l≤z. The note resolves this via
  disjointness of success and exclusion at q (`1−δ−ρ≤(1−δ)(1−ρ)`). Correct.
* **§6, the ≥3 large factors case.** At most two forbidden factors exceed z₀. With n≡1 (4) the count is even, and three
  would exceed n. Correct.
* **h=11.** It is excluded because h−2=9 is a square, so the first admissible h is 19, consistent with "h=19 eventually
  included".

## 3. Required fixes

1. **§0 Triage.** "NULL for pointwise ES; positive restricted almost-all theorem" is not an AGENTS §3 class. Write
   `Triage: NULL`, and optionally add a parenthetical saying the almost-all statements concern the walk apparatus.
2. **§0 Result and §1.1 heading and first paragraph.** State explicitly that (T) is solvable for every prime q∤pa (h≡−a/p),
   so the walks supply no constraint or information in §1.1. "Reversal" is the relabelling S↦−S, and §1.1 is the classical
   divisor test on `(hp+a)/q`. Rephrase "Reversing the tie walk transfers between types" to something like "On W=(hp+a)/q
   both classical divisor tests apply; at 3361 one fails entirely and the other pays".
3. **§1, after "Selecting the sign".** Add one sentence. For full-order q with `(p/q)=(P/q)=−1`, the common pair and either
   sign are automatic, so the single-q cross test is just p≡−2/h or −h/2 (mod q). The walk content is the j mod 4 coherence
   and the CRT compatibility (§4).
4. **§0 Label / examples.** The two numerical examples are exact computations with no script committed. Label them
   CERTIFIED (author hand or Python, independent Opus replay in this review), or commit a replay script.
5. **§3 wording.**
   * "remaining odd primes through K not dividing h" should read "not dividing h(h−2)".
   * The claim that retained h have `∑1/h≫log T` needs the interval form `∑_{h≤x}1/φ(h)=c log x+O(1)`, not just `≪log(2x)`.
6. **§6, size of 𝒫.** Mention the r=t case (`n=dr²`), which costs `≪X/z₀`. It is trivial but not stated.
7. **§1.1 example, last sentence.** "The reversed payment uses full gcd 101, not 11" is unclear. Say that the gcd of the
   denominators is D=101.
8. **Optional (scope).** Cite Vaughan's almost-all bound next to "no improvement of the general ES exceptional bound", so
   that no reader mistakes §2 for an almost-all advance.

## 4. Upstream UNROLL comparison

* §1's II row with `h=b²+2` is exactly UNROLL §7.3. FRESH extends it to all h≡3 (8) with h−2 a nonsquare and adds the I row.
* UNROLL §8 and §12 are **pointwise** constructions at every large hard p (partial hit, or approximation of the h=3 ray).
  FRESH §§2 and 6 are **almost-all** results that actually pay. Neither replaces the other.
* FRESH §6 does answer UNROLL §11's "Remaining question" ("another type of exit when this fails") in the almost-all sense on
  𝒫, where the h=3 exit is impossible. It does not answer it at a prescribed p.
* The analytic toolkit (the §11 Kummer field, the Chebotarev and norm ranges) is reused faithfully. The new middle-range
  weighted sieve (6) is needed because of FRESH's 1/log K scale, and it is correct.
