# REVIEW_RELAY_OPUSH — hostile cross-lab review of z129 RELAY §§6–7 (`397dfcfb6`)

Reviewer: Claude Opus (independent; author lab Astra/GPT). Object: `notes/z129/RELAY.md` at `397dfcfb6`. The delta
`adb193adb..397dfcfb6` touches only that file. It adds §6 (mixed valuations and unit digits, with a K-alternative
version) and §7 (all locally liftable triples mod M), plus §0 lines. There are no scripts or data. I read §§1–5 as the
interface only. They are covered by reviews A, B (§§1–3), C, D, E (§4) and F, G (§5). I also looked at the later
`d6e13cdad` only to avoid repeating fixes already applied to §5. Nothing there changes §§6–7.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §6.1, §6.2 or §7. The local algebra is correct in
both the regular and the singular case (`i>0`), including lifts at the prime 2, at `l|b₀`, at `b>0` and at `i=t`.
Three independent replays agree with it, with zero failures. All required fixes are about form, rigor of statement and
scope. One of them repeats, for §6's K-alternative version, the p-dependent index-list issue that F and G found in §5.
**No CLAIMED proof of ES. No major flaw.**

**Triage:** RECORD (structural, almost-all), not HEADLINE. §6 is the master theorem: t=0 gives §4, and e=0 with
`T=M` gives §5's units at height `M²`. §7 is a corollary of §6's K-version. Use one STATUS §1D row, mark it
"cross-review owed" until a second reviewer covers §§6–7, and check priority first.

## 1. Coverage

| item | method | outcome |
|---|---|---|
| (5) identity, `Cm=pj+d ⇔ m∣p+4Gd²`, `4x=p+k` | by hand | correct |
| §6 normalization `X=gac, Y₁=gav, Z₁=gcv`; necessity of (8) (multiply the ES equation by `pADBJ`) | by hand | correct |
| `g_*,c_*,v_*` formulas; (10) follows from (8) (difference is `aZ₁·[(8)]`) | by hand | correct |
| regular `i=0`, `b=0`: `m≡m_*` is a unit, `C≡Bc_*`, j has exact valuation f | by hand | correct |
| regular `b>0`: the j formula solves `pj+d=(4Gdj−1)Bc_*` mod `l^{b+t}`, its denominator ≡p is a unit, and it agrees with `Jv_*` mod `l^t` (unique solution of the same linear congruence) | by hand | correct |
| singular `i>0`: `l∤2ADJ` (so `l∤b₀`, f=0); w count `l^{b+i}` or `(1−1/l)l^{b+i}`; (11)₁ is a unit g-class ≡`g_*` mod `l^t` (via `d−m_*Bc_*=−pJv_*`); (11)₂ is a unit r-class; `p+4Gd²≡m(4GdBc_*−p)`, so `l^i∣p+4Gd²`; `k≡4GdBc_*−p` and `C≡Bc_*` mod `l^{b+t}` | by hand | correct |
| unit lift of r from `b₀` to `b₀l^{b+f+t}` (j moves with unit slope s), including `l∣b₀` | by hand | correct |
| (12) local accounting: per l, `l^{−(e+2t)}` (regular: `l^{−t}` from g, `l^{−(b+f+t)}` from r, `A,D` via `1/φ(b₀)`; singular: `l^{b+i}·l^{−(b+t+i)}·l^{−(b+t)}`); n is not paid twice; `(1−1/l)` losses are log powers | by hand | correct |
| (9) and §3 exponents: `b≈L³K/(ADBJT²)≥U^{(3−α)/4}/logs` against `J=U^{(3−α)/4−η}`; period `s₀PBJT²·r`, so `Z^{O(J)}=H^{o(1)}` | by hand | correct |
| disjointness at r across the K alternatives (`(g,a)` from `g a²`, then s from `s<4Gd`, m, w; the alternative is read off C mod `l^{b+t}` from p mod `l^{b+2t}`) | by hand | correct; n is the positive-depth P-part of s (fix 3) |
| §7: single zero impossible; two zeros force equal valuation ≥u (e=u suffices); all-zero choices `(u,u,u)` (odd l) and `(u+1,u+1,u)` (l=2); unit coefficients at the maximum slots in (8); test (8) mod `l^{t′}`; K = `l^{t−t′}` or `φ(l^t)`; cost `l^{2u−γ}(1−1/l)^{−1}`, so `ADBJT²/K≤M²·M/φ(M)`; switch α→α′, η′ | by hand | correct |
| §7 sharpness (unit triples mod a prime l are liftable, then §5) and §6 sharpness "on the subfamilies" (§5 at height `l²`) | by hand | correct |
| external inputs: Elsholtz–Tao Thm 1.1 (average `f(p)≍log³p` up to loglog), SCARCITY §2 (polylog τ of p-free `x≤Cp`, hence `ω=O(log V)`) | interface only | consistent with the use; not reaudited |

**Replays.** Each ran in a `mktemp -d` scratch (`/tmp/relayH.krkPEa/`, not committed) with `uv`, `ulimit -v ≤3·10⁶`,
`timeout ≤300`, one process, and under 60 s except `s7c`.
* `s6.py` (necessity and consistency). I built random actual (5) instances at `l∈{2,3,5,7}`, `t≤3`, with every
  A/D/B/J pattern. For each I read off the target and checked (8), `g≡g_*`, `c≡c_*`, `v≡v_*`, (10), the j formula
  (`b>0`), the (11) congruences and `k`, `C` mod `l^{b+t}` (singular case), and the column encoding. Result: 2,659
  regular with b=0, 135 regular with b>0, 71 singular, **0 failures**.
* `s6suff.py` (sufficiency). For a random target satisfying (8) and random p-digits, I built g from the prescribed class
  (CRT with the `s₀` test) and r from the prescribed lift, then p by CRT with `p≡−4Gd²` mod `m/l^i`. I then checked the
  realized exact valuations and unit triple mod `l^t`. Result: 2,726 regular and 299 singular (100 with `b>0`),
  **0 failures**. Squarefreeness of g was dropped here, since it only matters for disjointness.
* `s7.py`, `s7c.py`, `s7d.py`, `s7k.py` (the §7 local characterization). Brute force over exact rational l-adic points
  (x, y integers up to `l^N`, both signs; z rational) gives liftable ⊆ the note's characterization in all 73
  `(l^u,p)` cases, with `l^u≤49` and `2^4`, `3^3`. Constructive witnesses (exact rational points) exist for **all**
  12,960 predicted triples at `2^3, 2^4, 3^2, 3^3, 5^2, 7^2`. Hence the characterization is exact there. The
  brute-force shortfall is a search-range artifact at two zeros, which needs `x≡−y` to high order. The extension count
  K matches `l^{t−t′}` or `φ(l^t)` in all 8,148 non-all-zero triples. `(0,3,3)` mod 9 is correctly excluded.

**Not checked:** the §§2–3 analytic core (BV uniformity, squarefree sieve, T(q)/V⁴ moments, Bernstein), except at the
exponent level as it enters (12). For that I rely on A and B. I did not check §4's depth-zero local counts beyond the
interface used in §6 (C, D, E). I did not reaudit Elsholtz–Tao, SCARCITY §2 or z80 EXTREME. I did not check absolute
constants or log powers, and did no numerics in the asymptotic size regime (sorted order relies on `p>Z^{100}`). I did not
search the literature for priority (prescribed residues or valuations of ES denominators).

## 2. Substance: challenges raised and how they resolve

1. **Is (8) plus the valuation rule sufficient for §6, or only necessary?** It is sufficient. (8) is used only to
   derive (10), and the prescriptions then force the target. Confirmed by `s6suff` in both cases.
2. **Singular level with `b>0`.** This is the riskiest step, because one must know `m` to `l^{b+t+i}` to read `C` to
   `l^{b+t}`. The note does this correctly, and the representative of `c_*` is immaterial since `l^{b+i}∣wB`. Note
   that at `i=t` only solutions with `ord_l m=t` **exactly** are counted. That is harmless for a lower bound.
3. **Prime 2 and `l∣b₀`.** At 2, `m` is odd, so the prime is always regular. (8) itself rules out three equal
   valuations at 2. The j-lift has unit slope s. All of this is correct.
4. **§4's prime-3 rule.** At positive depth it must indeed be dropped, because the prescribed j-class is consistent by
   construction. §7 never puts 3 at depth 0 without `3∣A`, so the rule is never triggered there.
5. **§7 local liftability versus the cleared equation.** Zero l-adic lifts add nothing, since one zero forces two.
   "Liftable" is exactly: no single zero; and with no zero, the valuation rule plus (8) mod `l^{t′}`. This is proved by
   hand and confirmed by the replays. Assigning `e=u` to two zero slots loses nothing: liftability holds for every
   residue triple with two zeros, at every l.
6. **Quantifiers.** The requests (M, triple) are fixed before p is sampled and are active iff liftable at p's digits.
   There are polynomially many in U, K is fixed in advance, and the exceptions are absolute counts in each length-H
   window. M is measured against `log H`, not `log p`. "Least missed modulus `(log p)^{3/2+o(1)}`" mixes
   stretched-exponential exceptions (lower side) with `o(π(X))` exceptions (upper side, by Markov). "In prime
   probability" is therefore the right label. It is not pointwise.
7. **Supersession.** §6 contains §4 (t=0) and §5 (e=0, height `M²`). §7 contains §5 (unit triples at odd M), but not
   §4: encoding a valuation e through `M=l^{e+1}` costs about `l^{2e+2}`. §5 remains needed only as §7's sharpness
   witness.

## 3. Required fixes (by location)

1. **§0, Result (§6)/(§7).** Add explicit `Label (§6)` and `Label (§7)` lines. Supply: PROVED rel. BV, BT, Mertens
   and the divisor bound (the §§2–3 inputs). Sharpness: Elsholtz–Tao Thm 1.1 and PNT via §5 (so SCARCITY is not needed
   for the exponent 3 on §6's height). No CHARGE dependence; ineffective; priority unchecked. Also state `0<α<3`, the
   E bound and "any odd prime" (as §4/§5).
2. **§0 Review / Triage / STATUS delta.** Record this review. Mark §§6–7 "cross-review owed (second review)". Triage
   RECORD, not HEADLINE. In the STATUS row, say that §6 is the master statement, that the `(log p)^{3/2+o(1)}` scale is
   "in prime probability" (lower side off E, upper side off `o(π(X))`), and that it holds only on average over inputs,
   not at a fixed p.
3. **§6, "A version for several allowed extensions" and §6.2 (index list).** When the K choices depend on p mod T (as
   in §7, where the normalization uses p), `m_*`, i, n and the w-classes depend on p. State the p-independent index
   `(κ≤K, (i_l), w-tuple, a, g, s₀, r)`. Its small tests are: `p mod T` selects alternative κ, w lifts that
   alternative's `m_*` with exact valuation `i_l`, and the rest of (11). This is the same fix F and G required in §5
   and applied at `d6e13cdad`. In the disjointness sentence, say that n is recovered as the positive-depth P-part of s
   (s₀ is prime to 6P).
4. **§6.1, "Note (n,b₀)=1 by (10)".** This follows from the definition of `m_*`: `l∣m_*` forces `l∤4ADJ`, and g, a
   are prime to P. It does not follow from (10).
5. **§6.2, "losing at most t digits".** Replace with "losing exactly `i≤t` digits". Note that the read-off needs p mod
   `l^{b+2t}` at most, which is why the period contains T².
6. **§6 Theorem.** Add one sentence saying that the proof only uses (9) with `ADBJ=∏l^{e_l}` and `P≤U^C`. The
   `max(1,·)` in the height is §4's convention for charging absence, not a constraint of the proof.
7. **§7, all-zero at 2.** State `u≥1`, so `u+1≤2u`. State that the triples with two zeros are liftable for **every**
   residue of the third slot at **every** l, since this is the case a reader is most likely to doubt.

Optional: a one-line table in §6.1 of the per-prime local cost `l^{−(e+2t)}`, split into the g and r contributions
(as in §1 above), would make (12) checkable at a glance.

## 4. Labels, scope, falsifiers

* "PROVED rel. …" is appropriate for §§6–7 supply, conditional on the §§2–3 core reviewed in A and B. The local algebra
  added here is elementary and has been verified.
* Scope is correctly limited. §§4–7 vary the input prime, prescribe only places away from p, and are not strong
  approximation at a fixed input. Keep this sentence.
* F1–F4 are unaffected: no assertion at a square, composite or fixed family. Nothing here bears on pointwise ES or on
  the ES exceptional exponent, which remains weaker than the known `exp(−c(log H)^{3/4})`.
