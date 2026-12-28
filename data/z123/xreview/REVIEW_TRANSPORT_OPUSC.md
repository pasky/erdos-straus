# REVIEW_TRANSPORT_OPUSC — hostile cross-model review of TRANSPORT R2 (§§4–7)

Reviewer: Claude Opus (side agent z123-rtransportc). Author: Astra lane. Internal review only.

**Pins.** The base pin was `be6941320` (§§4–5), reviewed as `git diff e54484b0f..be6941320`. Two supplements followed:
`ef92b3fa9` (`git diff be6941320..ef92b3fa9`, §6 plus the §0 R2 line) and `124199718`
(`git diff ef92b3fa9..124199718`, §7 plus the §0 R2 line). **The final verdict is on `124199718`.** §§0–3 are out of
scope (see REVIEW_TRANSPORT_OPUS); the only parts of them I checked are the §0 R2 line, the R2 sentence in F4, and how
they fit with §§4–7.

**Verdict: ACCEPT-WITH-FIXES.** None of the fixes changes a theorem. There is one wrong explicit example (fix 1), one
misquoted word that does not affect the deduction (fix 2), and a few bookkeeping and clarity items. Nothing here is a
CLAIMED proof of ES and no major flaw was found. **Triage:** I agree with BARRIER-SCOPED / METHOD-CX: a supply of
signed targets whose two cancellation returns provably tie. STATUS delta: none. A FRONTIER §6 line at most (see the end).

## 1. What I checked, and how

Every deduction in §§4–7 was read line by line. The matrices were checked by hand for general t, a, b; the
cases I redid are listed below. I also wrote my own exact-integer replay (`/tmp/opusc/replay.py`, `d4–d6b.py`; not
committed, rebuilt from the definitions in THREE §8 and TRANSPORT §4). It has its own open-cell test: the ideal
quadrangle `Q={|Re x|<1,|x±½|>½}` meets `M⁻¹Q` in its interior iff the four image vertices do not all lie in one closed
gap of Q's vertex set on `P¹(ℝ)`. It also has a monotone-interleaving DP that checks a pair of positive words is
physical, and a 0/1-Dijkstra on (cell, last f letter, last g letter) that finds the cheapest path. All runs used one
process, `ulimit -v 2000000`, and finished in under 10 min in total. One §7 sweep hit its 200 s timeout and was **not**
rerun, at the director's request.

| item | hand | replay |
|---|---|---|
| §4: `M_U=M_V=R*`, the two "original second matrices", `(EGE)R*=DF` | ✓ general t | ✓ all primes `p=8t+9 ≤5953`; both U and V physical, and `U*` physical from R, for all 44 primes `≤1193` |
| §4: equal cost (switch-parity argument) | ✓ | ✓ implied by the r+1=2c checks below |
| §4: `c≥2` for `t>1` | ✓ (`1−4sh=−3, s=t`) | ✓ the minimum over **all** H is exactly `c=2` for the 12 primes `41…401`, and `c=1` at 17 |
| §4: the p=17 example | **✗** (fix 1) | `F_H=A²,G_H=AB` ends at `[[9,−2],[22,−3]]≠R`. `F_H=A⁵` gives R, is physical, and `H U*=(5,2,1;1,2,5)`, `H V*=(6,1,1;1,1,6)` are Type II (equations (5) checked by hand) |
| §5: `t=8ab+3a+3b−2`, `M=B^aRB^b=[−L,4;4,−K]`, the whole `(a+1)(b+1)` rectangle open, `N_A,N_B` and both transposition identities, `A^bN_A=N_BA^a=R*`, `U₀,V₀` ending at `N_A,N_B` and physical | ✓ general | ✓ all 36 ordered cases (18 primes, `193…2521`) with `p+16=(8a+3)(8b+3)` |
| §5: the four walks `J_iJ_j*`: exponent lists, `4ν=4`, reversed cells open and ≠O, reversed stretch equal to P's actual block | ✓ (all four lists recomputed) | ✓ same 36 cases |
| §5: `r+1=2c`, both cancellation returns being `H U*/U H*` or `H V*/V H*` | ✓ (traced each cancellation) | ✓ with the Dijkstra-optimal H. Here `r=3, c=2` in **every one** of the 36 cases. P was physical by the full DP in the 28 cases with grid `<4·10⁵` |
| §5: "the two projections are complementary but not co-usable" | ✓ any two of the four need different steps into or out of M | – |
| §6: `x,z` integral, H ends at R, the f word of P, `r=3`, no internal O (f-prefix lower-left ≢0 mod p) | ✓ incl. `2−11j`, `(−143,−495)→(−143,77)`, `a+z=(7p+233)/495` | ✓ p = 3361, 7321, 15241, 31081 (f words as stated: `(971,7,48,1,2,2,1)` and `(8979,7,440,1,2,2,1)`); H, U₀ and V₀ physical by DP |
| §6: `r_M=3` | ✓ all three cases (pure-A F, pure-A G, mixed), with the general-K algebra rederived | ✓ independent route: list **all** `II₁` triples `p=4af−(a+f)/c` and check that M is at no split of `F rev G`. 0 triples at 3361 and 31081 (consistent with THREE F4), 8 at 7321, 4 at 15241; M never appears |
| §6: arms `U_s` | ✓ general (matrix identity and the `h>1` truncation) | ✓ every `s|X, s≡1 (3)` at the 4 primes (e.g. `s∈{1,19,409,7771}` at 31081). `M_{U_s}=R*` and the AB walk closes at O. **DP physicality of `U_s` not run** |
| §6: CRT/Dirichlet multiplicity; "a missed window means all divisors are ≡1 (3)"; 31081 controls | ✓ | ✓ 31081 prime, `7771=19·409`, `7772=4·29·67`; QR claims by hand |
| §7: `r_M≠1` for general K with `L≥K` | ✓ (`wv=(K+1)/4` odd excludes `w=2`; `uw=L(K+1)/4−4<L²−4` needs only `4L>K+1`) | sweep aborted (timeout), not rerun |
| §7: bullet-1 H, bullet-2 H, the f lists of P | ✓ general congruences. Full matrix by hand at `p=41` (q=21, x=4, z=1: both sides `[[21,26],[4,5]]`) and `p=137` (q=7: both sides `[[−7,−108],[−2,−31]]`) | not replayed |
| §7: "joint failure ⇒ factor conditions" | ✓ the `3 mod 4` prime ℓ gives `(a,c,f;s,t,z)=(1,C,(p+1)/ℓ; C(p+1)/ℓ,1,C)`, which satisfies (5). The `3 mod 12`-type window uses that `3∤X` always, and `p≡2 (3)` hits at `d=p` | – |
| §7: many centers | ✓ `11^(2j−1)≡3 (8)`, `L≡3 (8)`, distinct M, the same automatic H (`p≡9 (16)`) | – |

**Not checked.** Upstream results were taken as stated: the geodesic/tree-itinerary realization (EISEN §10, MINWIND §5),
including the phrase "no common slit can occur with these two signs", THREE (16) openness and parity, the LOAN §2
rectangle, the LOAN §3/EISEN (5) signed winding formula, and SPLICE §1. My DP assumes that adjacent open cells are
joined by an edge (true by convexity and the tile tree). It does not model simultaneous common-slit steps. The following
were not run: the DP for `U_s`, any §7 replay, and physicality of P at the §6 primes (H, U₀ and V₀ were checked; the
P grid has ~10⁶ cells). No priority search was done.

## 2. Substance: what R2 does and does not achieve

The constructions are correct, and the note's own Gap paragraphs describe their limits accurately. To be blunt about how
much they add:

* **The tie is structural, not an accident of the examples.** Every target in §§5–7 is `J_iJ_j*`, where the arms meet at
  R* (or `N_A,N_B`) and differ only inside the central block. Cancelling such a target gives back the two donor halves
  `H·(arm)*` and `(arm)·H*`. These have equal cost by the §4 parity argument, so `r+1=2c` is an identity. It follows from
  the LOAN §2 converse and §4's equal-cost lemma. It is not evidence about payment. The same holds for every `U_s` of §6
  (same endpoint, same last letters), and the note says so ("the number of positions has not grown"). Finding many
  targets on one P therefore gives no extra leverage on ES. It shows that supply of single-stretch targets is not the
  bottleneck. The bottleneck is breaking the tie.
* **Empirical strengthening (EVIDENCE, not in the note).** With a cheapest H, every §5 case I tested
  (`p+16=(8a+3)(8b+3)`, `p≤2600`) already has `r=3, c=2`, and the global minimum over H of c is 2 for every tested `t>1`.
  So §6 and §7's "degree three at M" seems to be the generic situation, not something special to a progression. An
  author may want to note this. It weakens any reading of §6 and §7 as hard-won.
* **Scope is honest.** "Shortest" means `r_M` at the fixed center, not the minimum odd cost at p, as the note states in
  §6 and §7. The §7 window paragraph is stated as a necessary condition under the joint failure, and that is correct.
  F4's "compatible with no II₁ at 3361" is consistent: I found 0 `II₁` triples at 3361.

## 3. Required fixes (by location)

1. **§4, last paragraph (p=17).** `F_H=A^2` is wrong: it gives `[[9,−2],[22,−3]]`, not R. The correct value is
   `F_H=A^5` with `G_H=AB`, and then `D F_H R⁻¹=[−3,2;−2,1]` as displayed. Optionally add that `HU*=(5,2,1;1,2,5)` and
   `HV*=(6,1,1;1,1,6)` are Type II.
2. **§4, the `c≥2` paragraph.** "the g suffix of `U*` is `B^(t+1) A`" contradicts the star convention two paragraphs
   earlier: `U*` has f word `B^(t+1)A` and g word `BA^(2t+3)`. The deduction survives. Use the g suffix `BA^(2t+3)`,
   which forces `G_H=A^sB^h`. Note that `V*`'s g word `A^(3t+3)` alone would not suffice, since it allows
   `G_H=A^sB^hA^w`.
3. **§0 R2 line and Review line.** Replace "No review of R2 yet" with a pointer to this file. It should state the
   scope: §§4–7 at `124199718`, my replay coverage (§1 table), and the exclusions.
4. **§0 Label for R2.** §§6–7 also use CRT and Dirichlet (already written as "rel. Dirichlet"). §7 also uses the
   classical two-fraction window criterion and an explicit ★/Type II identity for a `3 mod 4` prime factor of `p+1`.
   Write out that identity (`(1,C,(p+1)/ℓ; C(p+1)/ℓ,1,C)`, `ℓ=4C−1`), or cite where it is proved, instead of "gives ★
   with outer letters …".
5. **§7, first sentence (clarity).** Say that the ordering `L≥K` is used only to get `(K+1)/4<L` in the mixed case, and
   that the pure-power cases need only that `(K+1)/4` is odd and `w+2<K`. This makes it explicit that swapping a and b
   gives a different cell, for which `r_M≠1` is not claimed.
6. **§4 openness sentence (clarity, optional).** The "opposite sides of zero" criterion is sufficient only. M itself
   fails it (both ends are negative) and is open by THREE (16), as §5 says. One clause in §4 would stop readers applying
   it as an iff.

## 4. Suggested master-file text

None for STATUS. At most one FRONTIER §6 line, merged with the THREE §12 / LOAN §10 tie entries: "Centered two-run
signed targets exist on explicit shortest-at-M degree-three returns (TRANSPORT §§4–7, PROVED rel. …). Every such target
cancels into two equal-cost halves (`r+1=2c`), so it cannot pay by itself; breaking the tie needs a different tail."
Label PROVED rel. the cited upstream results, plus Dirichlet for the infinite families.
