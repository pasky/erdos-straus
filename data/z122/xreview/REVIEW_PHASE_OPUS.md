# REVIEW_PHASE_OPUS — independent hostile Opus audit of z122 PHASE

Reviewer: Opus (Claude), side-agent `z122-rphase`, 2026-12-28. Author: Astra (z122 PHASE lane).
Pin reviewed: **`dd00678ec`** (`notes/z122/PHASE.md`, 181 lines). `git diff b417d43b5..dd00678ec` touches only that
note: the lane committed no scripts or data, so there was nothing to replay from the lane itself.
Inputs inspected at the interface level only: `notes/z121/PIVOT.md` §7 (the reset (7)), `notes/z121/REM.md` §§1,4
(the site algebra and the activation theorem (11)), `notes/z121/ESCAPE.md` §1 (2), `notes/z121/PACK.md` §6 and
`notes/z121/BUDGET.md` §1. These are taken as cited, with their existing Opus reviews.

## Verdict: **ACCEPT-WITH-FIXES**

I found no mathematical error. Everything I checked holds:
* the site and reset algebra of §§1, 5 and 7;
* the CRT/progression construction and its gcd bookkeeping;
* the majority large-factor lemma (§2), including its numerical constants;
* the elimination count (§3) and the Fejér-kernel character selection (§4);
* the odd-character variant of PACK §6 (§1.1);
* the reciprocity link and the GRH dense-list bound (§6);
* the least-v strictness variant (§7).

The algebra was checked by an exact replay at toy J with real primes of 1000–2600 bits (§3 below). All required fixes are
about scope and wording. One of them (F1) matters for how the result will be quoted: the "drops" themselves are not
shown to be unpaid. The obstruction lives on the **parent's** ESCAPE inventory and on an ordinary window, both
indexed by `a`. The δ-children are only realised.

There is no CLAIMED proof or disproof of ES, no major flaw and no service issue.

**Exact scope I accept** (relative to Dirichlet GRH only for the prime supply of H and the markers, and for §6; §§2–4
are unconditional):
At every sufficiently large hard prime p there are `p^(.5−o(1))` values `w∈[√p/1000,√p/900]`, each with `≫J=⌊(log p)^.02⌋`
chain divisors `a|x=p+w`. For each `a`, with `W=4w−a`, there is an odd character mod W with a fixed `(·/H)` component.
Its total weighted absolute phase on all primes of the ordinary inventory `p+W`, respectively of the fan inventory
`4p+W` (separately chosen characters), together with p and 2, is `≤exp(−(log p)^.1)`. Hence:
* the window `X=(p+W)/4` has no completion;
* no `E|4p+W` is `≡−1` or `≡−p mod W`;

and therefore the parent site `(q,u,t,v)=(7a,x/(7a),1,7)` fails its ESCAPE (2) tests on `qQ=7(4p+W)`. Separately, each
such parent has `≥2^(J−1)` signed, activated children by PIVOT (7) with `r'<4W<r=7W`. The §7 variant has both v least,
`r'<W` and `≥2^(J−4)` children, with ordinary offset 3W.

## 1. What was checked line by line

**§1 / §5 site algebra (hand + replay).**
* Parent: `w=qu−pt=x−p` and `r=28w−7a=7W`. The relation `qQ=7(4p+W)` follows from `a·Q=4x−a=4p+W`.
* Child: `q'u'=δQ·a/δ=4p+W=pt'+w'` with `t'=4, w'=W=r/v`.
* Residues: `δQ≡−1 mod 16` needs `4|u` (supplied by `w≡−p mod 28D`) and markers `≡1 mod 16`.
* Signs: `χ_p(q)=χ_p(7)χ_p(S)=−1`, because `(7/p)=(p/7)=1` on all six Mordell classes. The classes are 1, 2, 1, 2, 4, 4 mod 7,
  all residues. Likewise `(3/p)=1`, so `(H/p)=−1` forces `H≠3,7`; that is the only role of `(H/p)=−1`, and it is needed for
  the CRT moduli to be coprime.
* Divisibilities: `H∥W` follows from `4w≡1+H mod H²` and `a≡1 mod H²`. `B|X` follows from `4w≡S−p mod B` and `a≡S mod B`.
* Pairwise gcds of the W's are exactly H. The residues at 7, at the primes of D and at the primes of B are `−5p, −4p, −p`.
  P₀ leaves one residue to avoid and larger primes at most J. `log A≪J⁴log L` holds.
* Activation: REM §4 (11) needs only `r>0, p>16r²` and positivity. **No leastness of v is needed**. I rechecked its
  proof's hull inequalities at `v=7, a=⌊w/r⌋+1=1, C=27`: `q²λ≤3r²` and `q≤40r` hold trivially. `p>16w²` at both sites
  gives compulsion given (u,v).
* Non-terminal child: `r'=1` would mean `δQ≡−1 mod W`. But `δQ=δN/a` divides `N=4p+W`, so this is excluded by (1). This is
  the "by §1" in "Neither child nor parent is terminal"; the note should spell it out (F7).

**§1 "Effect on payment".** For composite W, ordinary completion at X is equivalent to some `d|(pX)²` with
`d≡−pX mod W`, and `d>0` is forced. Then `d/(pX)` is a signed product of primes of pX with `|e_b|≤v_b(pX)`, of value −1.
Subadditivity of absolute phase together with `χ(−1)=−1` excludes this. On the fan row, `χ(E)≈1` while `χ(−1)=−1` and
`χ(−p)≈−1`. ESCAPE's tests on `7N` mod `784W` automatically have `7∤E`, since `E≡−1 mod 7` is forced, so they reduce to
`E|N`. The claim is correct.

**§2 majority lemma (hand, plus a numerical sanity check).** Every exponent checks:
* second derivative `≍jpAd²/R³ ∈ [p^−.51, p^−.44]`;
* `M≍R/(Ad)≥p^.489`;
* discrepancy `p^−.03`;
* error `≤p^(.47+δ)≤p^.48` per d, so `p^.49` summed over d; this is negligible against `T/A` after summing φ(A) classes,
  since `A=p^o(1)`.

The worrying high-power terms are handled correctly. Bases below the band have only `O(p^(.5−δ)L)` powers up to the upper
endpoint, each with rounding error `A/T`. Squares of band primes give `O(p^{2δ})` entries. Cubes cannot occur.

The moments check: `Eg=.1`, `Eg²=.005+.01`, `√(.502·.015)=.0868<.087`, and `Pr(B)<.489+o(1)`. One unstated step: "mean
sawtooth error" from discrepancy is Koksma's inequality (ψ has bounded variation). It is standard, but add it to the
label (F5).

Numerically, at `p=10¹²+39` with `T=√p` and `δ=.001`, the fraction with a prime factor `>p^(.5+δ)` is:

| location | modulus A | fraction |
|---|---|---|
| p | 1 | .712 |
| p | 77 | .728 |
| 4p | 28, with c=0 | .640 |
| 4p | 1 | .756 |

All are comfortably above .51.

**§3 elimination.**
* The quantifier order is right: the exceptional set is the union over **all** lists and coefficients, so (3) holds at a
  good W for every list chosen later.
* `F≠1`: the p-valuation is `j_R`; otherwise unique factorisation applies, since the aux primes are prime to 2N. F is
  positive, so `num±den≠0`. Its log height is `≤exp(3L^.1)`.
* Number of moduli: `exp(O(L^.3))` M per (T₀, coefficients).
* List cost: `exp(100εL+10εL+o(L))`.
* ω-discard: `2^{L^.2}≫exp(L^.13)`, using `Στ≪√p L`.
* Total `p^(.5−δ/2+o(1))`, which is negligible even on the w-progression (`A≤exp(L^.12)`).

**§4 characters.**
* Even characters of M average a monomial to the indicator of `{±1}`, and (3) excludes that.
* Kernel: `|F_B|⁴` has degree `2B−2`. The mass function `|(1−z)F_B²|²` has degree `≤2B−1≤3B`, so the ensemble equals
  Haar on both. Replay: `B²·E|1−z|² → 3`.
* Errors are `≪√L/B`; this gives (1) with room to spare and `L^−9.5<L^−8` on the aux list.
* Odd character via the `(·/H)` component (`H≡3 mod 4`); CRT on pairwise coprime `M_i`.

**§1.1 (odd PACK §6).** Restricting to odd weak characters works:
* maximal dissociation still gives `{0,±1}` expansions;
* the exceptional count and the block and reserve bounds are unchanged;
* the autocorrelation at −1 is `(1/g)(Σ_even−Σ_odd)|μ̂|² ≥ (1/g)(1−1/(2g))>0`;
* S∩T cancels to digits `0,±1`.

Correct.

**§6.**
* `(b/W)=(−W/b)=(gp/b)=(b/p)` on odd primes `b|gp+W`, for `W≡3 mod 4`. The §7 variants `(−W/b)` for `W≡1 mod 4` and
  `(b/3W)` also hold. Replay: 73,932 checks, 0 failures.
* (5): the bound `Σ|ρ|^−2≤log f+o(L)` via the real part at `σ=1+L^−.5` is right under GRH.
* Shares: `C−(log f/L)√C` is `2−.5√2=1.29` for the first claim and `3−1.5√3=.40` for the second; for the third,
  `16−3·4=4`. All are positive.

**§7.**
* The parent `q=a≡3 mod 16`, `v=t=1`, `r=W≡1 mod 4` gives the fan row `4p+W`, which is exactly ESCAPE (2) with ρ=W,
  v=t=1 and `(S,4ρ)=1`.
* The ordinary offset 3W is a projection mod W.
* `z=Q/(4W)=p/(aW)+1/(4a)`, and `{δz}>3/4 ⇔ r'<W`.
* Second derivative `hp^(−.5+o(1))`.
* Covariance `O(g²/(δ₁δ₂))=O(L^−90)` for distinct squarefree marker products.
* Chebyshev within each parity; `(1/8)·2^(J−1)=2^(J−4)`.

Correct.

## 2. Challenges, debate and required fixes

**F1 (§0 Result/Scope, §1 table and "Effect on payment"; substantive scope).** "Many strict signed, activated sibling
drops … each with a matching ordinary window … odd characters … on all the paid factors" invites the reading that the
*drops* are unpaid. They are not shown to be:
* The fan row `4p+W=q'u'` is the **parent's** reduced ESCAPE inventory `qQ/7` (ρ=7W; in §7 ρ=W). It depends only on `a`,
  so all `2^(J−1)` δ-children of one `a` share it.
* The children's own site tests, ESCAPE (2) on `q'Q'=16v'p+r'`, are not addressed.

Required: say explicitly that the obstructed objects are, per kept `a`:
1. the ordinary window `X=(p+W)/4` (or `(p+3W)/4`);
2. the parent site's ESCAPE (2) cut. In §7 this exhausts the (19a) integrality test on that ordered pair, by ESCAPE §1.

The δ-children are realised (strict, signed, activated) but **not** shown unpaid at their own sites. "Branch" should
mean the index `a`.

**F2 (§0, Screening; overstatement of coherence).** The "coherent / compatible" phase across branches comes almost for
free. By construction the `M_i=W_i/H` are pairwise coprime, so any family of characters with a common H-component glues
by CRT (§4, last sentence). The only shared information is the single component `(·/H)` at one prime `H≤L^10`. Hence
"arithmetic compatibility on the overlaps" (Screening) means compatibility on an overlap that is just H.

Required: state this explicitly. Also state that the barrier says nothing about cross-branch arguments using branches
whose moduli share a large common factor, or the **same** character on both rows at one W. On the latter, §8 shows the
only forced mixed relation is the tautological `4(p+W)≡4p+W`, and the obstruction there is open.

**F3 (§0 "exponentially small", §1 (1)).** `exp(−(log p)^.1)` is `p^(−o(1))`, not exponentially small in any usual
parameter. Write the bound itself. The useful content is the margin: any total `<1/2` already obstructs, so (1) tolerates
an `exp(L^.1/2)` exponent enlargement. Say that instead.

**F4 (§1 "adaptively").** The prescription theorem allows a list at W to depend on the rows and on other rows' choices,
but **not on `χ_W` itself**. The character is chosen after the list. §6 shows that lists chosen by inspecting χ
(`≫L²/log L` primes through `O(L²)`) must contain primes where χ is far from 1. "Adaptive" should be qualified this way.

**F5 (Label).**
* Separate the inputs: §§2–4 and §7's strictness are unconditional (sieve, second derivative, Erdős–Turán, Koksma).
  Dirichlet GRH enters only for the prime supply of H and of S and B (`[L^8,2L^8]`, `[L^90,2L^90]`) and for §6.
* Add Koksma or the bounded-variation transfer used in §2.
* "Standard prime character bound" means the twisted GRH PNT error `O(√Y log²(qY))`; name it.

**F6 (§1 "prescribe the value −1").** Prescribing `χ(ℓ)≈−1` excludes `ℓ≡+∏b^{e_b}` but **not** `ℓ≡−∏b^{e_b} mod W`, because
`χ(−1)=−1`. Either restrict the sentence to unsigned rewrites, or prescribe `χ(ℓ)≈i`, which excludes both signs at margin
`1/4`.

**F7 (§5 last sentence).** Spell out why the child is not terminal: `r'=1 ⇔ δQ≡−1 mod 4W`, and `δQ|4p+W`, excluded
by (1). This is correct but currently only alluded to.

**F8 (form).** Rewrite cryptic phrases so that a reader of the note alone can follow them:
* F2 screen: "the ties `16` below are for four";
* §1: "projecting at 4", "in log weight", "half-main term";
* §7: "The displayed saving follows from at least one unmatched marker".

Also note in §1 that `(H/p)=−1` is used only to force `H≠3,7`.

**F9 (triage).** BARRIER-SCOPED is acceptable, but this is really a **METHOD-CX**: it is a counterexample family to the
proposed "contradict PACK §§6–7 inverse characters across branches" shortcut. It has the same root cause as the z121
`BUDGET.md` §4 item already in FRONTIER §6: information at coprime moduli does not interact.

Required: merge it into that z121 line (FRONTIER ≈ line 1588); do not add a new line. Add a WAVES line; STATUS delta none
(agreed).

There is relevant in-campaign context to cite, in addition to z108 POWER §7 and BUDGET §§3–4:
* z103 `FOURIER.md`: hitting subboxes pass joint odd-character Gram tests;
* z117 `CAT4.md` §9: signed divisor ratios miss −1 at forced windows.

No external priority question arises, since single-window odd-character obstructions are classical.

**Points I challenged and that survived.**
* High prime powers in §2: handled.
* Uniformity of the §3 exception set over adaptive lists: it holds, being a union bound.
* Whether REM §4 tolerates non-least v=7: yes.
* Whether ESCAPE's 7N tests could escape through `7|E`: no.
* Whether the §6 dense bound contradicts the §1 sparse prescriptions: no. The list size `εL/log L` is far below
  `L²/log L`.
* Whether `Q≡−1 mod 16` really holds: it does, because `4|u`.
* Whether `H∥W` and the gcd claims survive the extra overlap classes: they do. The only primes in P₀ already constrained
  are 2 and 7 (and 3 in §7, where `w≡2 mod 3` already gives `W≡1 mod 3`), and none of them divides a difference in a
  way that matters.

## 3. Independent replays (scripts kept outside the repo; reproduced in the Appendix)

All replays ran with `ulimit -v ≤3 GB` (actual use far below 1 GB), one process, `timeout`.

1. **Exact algebra of §5 and §7 at toy J=2,3,4** with real random primes `p` in the hard classes, of 1000–2600 bits.
   The construction followed the note: H least with `H≡3 mod 4, (H/p)=−1`; S and B from negative primes in the
   prescribed classes; `b₀=1+16H²·c·B·P₀`; `a_i=S b₀^{2i}`; w the first element of the CRT progression in
   `[√p/1000,√p/900]`.
   * Asserted: every identity (`w=qu−pt`, `r=7W` or W, `aQ=4p+W`, `q'u'=4p+W`), `Q≡δQ≡−1 mod 16`, `χ_p(q)=−1`, `H∥W`,
     `B|X`, marker classes and signs, `0<r'<4W<r`, `p>16max(w,r)²` at both sites, and `pairwise gcd(W_i,W_j)=H`.
   * Signed children: exactly `2^(J−1)` per a, matching the note's claim.
   * §7 strict (`r'<W`) signed children: `0,0 | 1,0,1 | 2,1,3,1` per a. This is consistent with the asymptotic
     `≈1/4·2^(J−1)` fraction, which the note only asserts after Chebyshev at large J.
   * The selection by §2 and §3 (large prime and no small relation) was **not** replayed, since it needs factoring of
     numbers at the 1000-bit scale.
   * Overlap avoidance was implemented only for prime factors `<10⁵` of the differences; the gcds were checked directly.
2. **Payment logic with composite W**, for all primes `p≡1 mod 4`, `p<4000`, and `W≡3 mod 4`, `W<120`:
   * the brute-force completion matches the divisor criterion `d|(pX)², d≡−pX mod W` in all 8,058 cases;
   * among the 2,285 cases where `−1∉⟨primes of pX⟩ mod W` (an exact odd character trivial on the inventory), there are
     0 completions;
   * among the 1,184 obstructed fan rows, 0 have a divisor `≡−1` or `≡−p mod W`.
3. **Reciprocity link** (§6, §7): 73,932 checks of `(b/W)`, `(−W/b)` and `(b/3W)` against `(b/p)`, with 0 failures.
4. **Constants:** kernel `B²E|1−z|²→3`; Cauchy–Schwarz `.0868`; §6 shares `1.29, .40, 4`; hard classes mod 7 and 3.

**Not checked:**
* the upper linear sieve bookkeeping, beyond its shape and exponents;
* the GRH explicit-formula constants in (5), beyond the leading `Σ|ρ|^−2≤log f+o(L)` step;
* REM §4, UNWIND §9 and PIVOT §7 themselves (taken as cited);
* PACK §6's internal constants;
* any instance satisfying the §2 and §3 selection.

## Appendix: replay scripts (as run; `uv run --offline --no-project --with sympy[ --with numpy] python …`)

`alg.py` (core loop, abridged to the asserted checks):
```python
# per variant (1: q=7a,v=7; 2: q=a,v=1), J in {2,3,4}; p random hard-class prime, bits grown until progression fits
H = least prime ≡3 mod 4 with (H/p)=−1;  c = 7 or 3;  m16 = 16H²
S = odd # of negative primes ≡1 mod m16·c (one ≡p mod 7)  |  variant 2: J negatives ≡1 mod 48H² plus one ≡3 mod 16, ≡1 mod 3H²
B = J negative primes ≡1 mod m16·c;  P0 = ∏ primes ≤ 2J+7;  b0 = 1+m16·c·B·P0;  a_i = S·b0^(2i);  D = a_J
w ≡ −p mod 28D (v2: mod 4D, w≡2 mod 3),  4w ≡ 1+H mod H²,  4w ≡ S−p (v2: S−p/3) mod B,  avoid 4w≡a_i at small overlap primes
w = first element ≥ ⌊√p/1000⌋ of the progression (assert progression fits in [√p/1000, √p/900])
for each a: q,u,Q,r,W; assert w==qu−pt, r==7W|W, p>16r², p>16w², (q/p)=−1, Q≡15 (16), H∥W, B|X, aQ==4p+W
  for each squarefree δ | markers: q'=δQ≡15 (16), u'=q/(vδ), q'u'==4p+W, v'=⌈q'/4W⌉, 0<r'<4W, p>16max(W,r')²; count (q'/p)=−1, r'<W
assert gcd(W_i,W_j)==H
```
`sem.py`:
```python
for p prime ≡1 (4) < 4000, W ≡3 (4) < 120, X=(p+W)/4, gcd(pX,W)=1:
  G = subgroup of (Z/W)* generated by primes of pX;  ob = (−1 ∉ G)
  c = brute force: ∃ y: W/(pX) − 1/y = 1/z;   assert c == ∃ d|(pX)²: d ≡ −pX (W)
  record ob ∧ c  (found 0 of 2285);   fan: G2 from primes of 2pN, N=4p+W; if −1∉G2 check no E|N with E≡−1,−p (W) (0 of 1184)
```
