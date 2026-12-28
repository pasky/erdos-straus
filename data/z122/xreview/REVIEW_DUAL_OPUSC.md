# REVIEW_DUAL_OPUSC — hostile cross-model review of DUAL R2 (§§10–13) at `b57e75aba`

Reviewer: Opus 5.5 (Claude), independent of the Astra author. Object: `git show b57e75aba:notes/z122/DUAL.md`, R2 delta
`git diff 809cd3a99..b57e75aba` (note only; no scripts or data in the delta). §§1–9 (R1) are taken as stated per the
earlier report `REVIEW_DUAL_OPUS.md`; only their interface with R2 is checked here.

**Verdict: ACCEPT-WITH-FIXES.** No CLAIMED proof, no major flaw. The §§10–12 deductions hold line by line. The fixes
concern labels, wording, triage, explicit constants and framing. R2 is an *access* result: every payment it reaches is
the classical tied-modulus divisor event on `4p+D` (FRONTIER §3 B2). The note says so in substance (§13 Gap) but
should name it.

## 1. Coverage

**Checked by hand, line by line:**
* §10 (6) against REM §1 (1) and REM §4 (11): the letter map is `q→z, (s,t)→(S,T), Q→L, (u,v)→(I,B), w→E, r→R, b→4c`;
  `zL=4cp+R` is right.
* Short leg: `E∈[az,2az)`, `0<R<8az`, `R≡1 mod 4`, and `z|4I−1` is solvable. 48 has slack; 32 suffices.
* Whole-product lemma (7) in both directions. `(T,a)=1` because `a|z=4ST−1`, and `(B,λ)=1` because `λ|L=4IB−1`; these
  force `B=a, T=λ`. `E=(g+λD)/4` is correct. Also checked the necessity bound (8) via `16c≤(z+1)(z+R)` and `|R−cD|<m`,
  and both entries: `a=λ=1` uses `n≡3 mod 4`; `a=z, λ=3` uses `z≡−1 mod 12`, `4z|3N+1`.
* "Why change the two levels" parity remark.
* §11 (9): `w=D₀`, `W=u+j`, `D₁=s(16j+1)=s+(q+1)j`, `N₀=qu`, `N₁=qW`. The q-site defect is `r=16j+1`, both D are
  `1 mod 4`, and (10) gives `4z|3N_i+1`.
* (11): `B` is least. There is no REM (3) drop because `J₀=D` and `R<4D`. Defect 1 holds iff `16D|m+1`. Checked the
  Type II identity `(D,h,4,k)`, signedness via `(−D/m)=−(m/D)=−1`, the Type I split `X_m, phX_m/D, hX_m/4` with
  `χ(m)=−χ(D)` and `χ(h)=−1`, and the three-step communication route.
* Static/additive exhaustion. Static: `16x=D+im`, `Dy=1+lm`, then `(il−D)m=2D−Dl−i`, which forces `i=D, l=1`. Additive
  II: the coefficient comparison forces `4|h`. Additive I: positive indices need `m>2D²`; then `ij≤4(h+4)²`,
  `(jD−(h+4))²=0`, and `δ=4X_m/D` gives `4D|X_m`.
* §12, all supply and CRT bookkeeping:
  * the q classes are reduced (uses `p≡1 mod 3`, true for Mordell-hard p);
  * `3∥4p+s`, `3∤q+1`, `z|12p+3s+1` follows from `16(12p+3s+1)=192p+3q+19`;
  * inclusion–exclusion with `3^ω` terms; the local product is `≥2^{−ω}`;
  * the u-progression has length `≫P^{1.8}`; CRT solvability of `M₁G₁|W` uses `(q+1, M₁G₁)=1`;
  * `(u,W)=(u,4p+s)|3`; `16W=(q+1)Q−64p` gives `(W,Q)=1`;
  * tag sizes `G_i≤P^{.5}`; divisor count `2^{⌊ε log p/(40 log log p)⌋}`, divisors distinct;
  * `m≥A/G_i>p^{1−2ε}`; (8) for entries `≤2P`; `D>h+4` kills the additive test;
  * the six-step cross-construction route; access from §2's bottom (`X^.008≤√p/(96P)`).

**Independently replayed** (`uv`, `ulimit -v ≤3 GB`, one process, scripts in `/tmp`, not committed):
1. **§13 example: all 40 assertions pass** (sympy).
   * p is prime, `p≡1 mod 840`, and the factorisation of `p−1` is as stated.
   * Identities (9) and (10) hold. `χ(79)=χ(11)=χ(1487)=χ(22068031)=−1`.
   * Start packet: `S=1`, `zI=pT+E`, product `33N₁`, `R=116325<√p/4`. The restores at 1487 and at q satisfy (7).
   * `m=u/677`, `m>40√p`, `m+1=16·49·28148`. The (11) packet has `B=112592, R=1`.
   * The ES identity `1/(Dhk)+1/(4pDk)+1/(4phk)=4/p` holds exactly.
2. **Lemma (7), exhaustive:** 60 primes `p≡1 mod 4` near 10⁵, `D≡1 mod 4` up to 57, `z≡3 mod 4` up to 399. This is
   90 000 triples, 3 280 with packets. The directly enumerated packets with `R=cD` are compared with the λ-parametrisation:
   **0 mismatches.** The enumeration is complete because `R=cD` forces `B|z`.
3. **§11 static/additive iff, using full ES completion tests** (any `d|N²` with `d≡−N mod m`; not the note's reduced
   form):
   * 1 033 random cases (p hard-type, `≡1 mod 24`, in `[10⁹,4·10⁹]`; all divisors `m≡3 mod 4`, `m<p`,
     `m>5(h+4)²D²`), plus 300 planted static positives and 300 planted additive positives: **0 mismatches**.
   * Outside the size hypothesis, 85 of 409 small-m cases deviate. The hypothesis is genuinely needed.

**Not checked:**
* the asymptotic replay of §12; a toy end-to-end §12 CRT construction script timed out and was dropped at the director's
  request, so the §12 CRT is checked by hand only;
* GRH error-term uniformity beyond the exponent level;
* REM §4 itself (activation, taken as cited) and FREEDOM §2 (taken as stated; the short leg is rederived and rechecked
  here);
* R1 §§1–9 (separate report);
* priority or literature.

## 2. Findings and required fixes

**F1 (§0 Result R2, wording; required).** "exponentially many proper divisors" is misleading. The count is
`exp(c_ε log p/log log p)=p^{o(1)}`, the divisor-bound scale. Say that.

**F2 (§0 Label R2, required).** "PROVED §§10–13" covers too much.
* §13's example is an exact finite computation: it is CERTIFIED, replayed here (§1.1), with no committed script.
* The "Gap" paragraph is Assessment.

Suggested label: PROVED §§10–12 (rel. as stated), CERTIFIED §13 example, Assessment §13 Gap.

**F3 (§0 Triage, required).** "scoped positive transfer" is not a triage class in AGENTS §3. Proposal: **NULL (access
lemma; ends at B2) — WAVES only**. Optionally merge it into the existing FREEDOM reachability line in FRONTIER §6, which
has the same root cause ("with rebounds no reachability obstruction survives"). R2 extends that line from endpoints
`m≤√p/(48q)` to large divisors of an exposed `4p+D`, `D<√p/16`.

**F4 (§11 exhaustion hypothesis, required).** "`m/((h+4)²D²)→∞`" is stated as a hypothesis on a single m. Replace it by an
explicit bound. `m>5(h+4)²D²` with `D≥5` suffices:
* static needs `m>D²`;
* II needs `m>D+(h+4)²/4`;
* I needs `m>2D²` and `m>4(h+4)²D²+4(h+4)²+2(h+4)D`.

The replay in §1.3 used exactly this bound, and below it the iff fails (85/409), so the constant matters.

**F5 (§10, §12: "hard prime", minor).** "hard" is not defined in DUAL. Say "Mordell-hard (`p≡1,121,169,289,361,529 mod
840`)" and note the use of `p≡1 mod 3`: without it, the class `q≡2−p mod 9` in §12 is not reduced.

**F6 (R2 Screening / §13 Gap, required framing).** State explicitly where R2 ends.
* Every payment R2 reaches is a static or additive split of `4p+D_i` with `m≡−1` or `−p mod 16D_i`. That is the
  tied-modulus divisor event of FRONTIER §3 B2.
* On the §12 arms `D_i≍p^{.5−6ε}…p^{.5−5ε}`. The additive route is impossible (`D>h+4`), and the static route needs
  `16D|m+1`, so heuristically the `p^{o(1)}` exposed large divisors pay with expected count `≪p^{−1/2+o(1)}`.
* The access theorem therefore increases reachability, not payment probability. Only the inverse test at `pY_m` is left
  undecided, as the note says.

Add one sentence: "R2 ends at B2."

**F7 (R1↔R2 interface, minor).** The R1 Result headline ("cannot break the product-reset trap even at small nonterminal
defects") stays true only because R1's trap caps defects at `H₀=⌊log log X⌋`. §12 shows that with activated defects
`<√p/4`, §2's bottom reaches the §12 arms in ≤3 steps. Put this pointer into Scope (R1) or into the trap paragraph of §2,
not only in §12.

**F8 (§0 Scope R2, minor).** Add "asymptotic, numerically vacuous". `G_i≤P^{.5}` alone needs `640 log log p+O(1)≤.005 log
p`, i.e. `log p≳2·10⁶`. Also `P^{.2}` must exceed the first admissible z.

**F9 (§0 Review R2).** Fill in a pointer to this file.

**Non-issues examined (no fix needed):**
* `T=B=1` short-leg activation: `R<8az` and `48az≤√p` give `R<√p/6`.
* Integrality of E in the `a=λ=1` restore: `m+D≡0 mod 4`.
* Whether (8) misses splits of m across both diagonals: no, because only `m|zL=4cp+R` is used.
* Whether `3|M_i` breaks `(u,W)≤3`: no, because `3∥4p+s`.
* `(W,Q)=1`: from `Q<p` and Q odd.
* The q-avoidance is compatible with the progression step: q is prime to the step.
* Cross-construction distance: ≤5 steps is achievable, so 6 holds.

## 3. Triage and STATUS

Triage: **NULL (access lemma; ends at B2)**, WAVES only, or a merge into the FREEDOM reachability line in FRONTIER §6.
STATUS delta: none (agree). There is no claim about ES or eventual ES, and no CLAIMED item.
