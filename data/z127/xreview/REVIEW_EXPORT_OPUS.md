# z127 master-export review (independent hostile, Claude Opus 5.5)

Pin: `178cf178c` (diff `446540a69..178cf178c` on `STATUS.md`, `WAVES.md`, `FRONTIER.md`, `OPERATIONS.md`; source notes `notes/z127/*.md` at the same pin).
Author of export: Astra (director). Reviewer: Claude Opus 5.5, other lab.

## Verdict: ACCEPT-WITH-MINOR-FIXES

No serious problem. ES stays open everywhere. No claim is mislabelled as a proof of ES. The two RECORD promotions (STATUS §1B, §1D; FRONTIER §5, §6 line 1526) follow their notes' §0 STATUS deltas. They have the required cross-lab reviews (LEAST: Opus A–B §§0–4, C–E §§5–8; BANK: Opus A–F). Labels, inputs, effectivity split (LEAST §§1–3 effective, BANK §§1–6 and LEAST §§5–8 ineffective) and "repository only / no priority" are correctly carried over. Every one of the NULL, BARRIER-SCOPED and METHOD-CX lanes stays out of STATUS. STATUS is exactly 250 lines (at the cap) and the physical item lengths are unchanged. The WAVES z127 entry is 9 lines. There are 42 xreview files, matching the WAVES `R` count. Lane count 12 + director BANK matches `notes/z127/`.

## Checks made

* **LEAST §§1–3 (record, §1D).** Read §§1–3 line by line against the STATUS and FRONTIER text. The checks:
  * The reduction to `[G:H]` odd, H without p, gives `K_gen ≤ K_sub ≤` the bound.
  * The §2 Burgess and Mertens mass `≥1/2−log u` with `u<√e`, and the BT sign discard `O_κ(2^{−|J|})`.
  * The §3 sign table: M is `(−,+)` and b is `(−,−)`. Here b|M because `qh≡−p mod b`.
  * The small-ℓ branch via Linnik, the `p≡5 (8)` branch at `k=3`, and the CRTWIND L4 fallback, where `(M/k)=(k/p)=−1`.

  Effectivity is justified by effective Burgess, BT and Linnik, with a computable B. The ℓ-form bounds `ℓ^{1+(53/36)θ}` and `ℓ^{1+(3/2)θ}` that STATUS retains reproduce the old `0.1855` and `0.1862` at `ℓ≤p^{θ+ε}`, so the rewrite is consistent. No master file except the dated WAVES and OPERATIONS history still quotes `0.1855` or `0.1862` as current.
* **LEAST §§5–8 (record, §1B).** I spot-checked the §8 identity `1/x+1/Y+1/Z₃=4/p` and `qS | 1+w`. That divisibility holds at q because T₁ is odd, and at each `t|S` because `(A₁/t)=−1` and `(t−1)/2 | T₁`. I also spot-checked the parity `v_l(w)≡v_l(x)`, which gives `den Z₃=r²`, `rad r|Y` and `(r,2p)=1`. I did not re-derive §§6–7. They rely on reviews C–E.
* **BANK §§1–6.** Scope only: STATUS and FRONTIER correctly say "full unit generation", "ineffective", "not divisor budgets" and "no cap record".
* **2521 (BANK §6, z81 CAP_ZERO §3).** Independently replayed (Python, <1 s):
  * `x=633=3·211`.
  * `211≡2 mod 11` has order 10, and `211⁵≡−1`.
  * The divisors of `px` mod 11 are `{1,2,3,4,6}`, disjoint from their negatives.
  * A direct search finds **no** integers y,z with `1/y+1/z=4/2521−1/633`.

  Credit to z81 CAP_ZERO §3 is given in WAVES, FRONTIER and BANK. Confirmed.
* **BANK §8.** I checked the algebra by hand: integrality via `x/G≡−u²`, `0≤e<u`, `j≥1` from `Gk²=o(p)`, `k|u+v`, `4G(uv+ke)=p+k` and the final test `u | x/G`. I also checked the large-ℓ sign bookkeeping: F letters and `−p` have equal signs at q and h, and b toggles both, so exactly half of the G work. I then ran a toy replay of the small-ℓ branch: `p≡1 (8)` in `[10⁹,10⁹+2·10⁵]`, `F=105/ℓ`, k the least prime `≡−p mod 4ℓF` with `4ℓFk²<p`. It produced 8,656 states, all satisfying every displayed relation, with exactly one of `d, ℓd` admissible each time. Scratch `/tmp/z127audit_opus/`, memory-capped.
* **Spot checks of the other lanes.** I compared the §0 Result/Label/Triage lines of MIDDLE, WRAP, CHORD, SIGNED, PARABOLA, WILD, ORDER, FRESH, CONTACT, TWO and LIFT against their WAVES and FRONTIER §§6–7 wording. Apart from the FRESH item below, they match.

## Required fixes (minor)

1. **STATUS §1B z127 RECORD and FRONTIER §5 (same sentence), plus STATUS §0's "no GRH" sentence.** Add one clause, for example "Rel. Lean-checked Dirichlet GRH (unrefereed) z85 CAP B already gives `4x−p ≤ (log p)^{O(1)}` with a smaller log-cap scale (`notes/z85/CAP.md` B); the z127 gain is unconditional only." Reason: STATUS treats Lean-checked GRH as a verification event that upgrades vetted Dirichlet-only GRH clauses. A reader of STATUS alone would otherwise take the p^{θ+ε} window as the best known simultaneous window and cap. LEAST §5 itself makes this comparison.
2. **WAVES z127 FRESH clause.** The text "align on both walks almost always (count for p≡1 (8) CONDITIONAL on Dedekind ERH)" puts the label on the wrong word. In FRESH §0 the almost-all statement (§2) is itself CONDITIONAL on Dedekind ERH, and §6 is too. Only §§1–1.1 and the examples are unconditional. Write "almost always, CONDITIONAL on Dedekind ERH (FRESH §§2,6)".
3. **FRONTIER §5, BANK §8 clause.** The input list "rel. LEAST, PNT and z116 §19.2" should also name effective Linnik, as BANK §8 itself does. A lower-scale count, Chebyshev, suffices for `ω(F)`, but PNT is harmless there.
4. **STATUS §1D (optional, readability).** The row now opens with "**(z127 RECORD, repository only)**". The z82/z83 CONDITIONAL `g(p)=11` and two-factor items and the CERTIFIED `g=127` census that follow now read as if they belonged to that record. Restore a neutral lead-in such as "Pointwise effective breaks." before the tag. Optionally add "(the Burgess least-nonresidue exponent)" after `θ=1/(4√e)`, for proportionality.

## Not checked

* LEAST §§6–7 bank and collision arguments, and the z85 Lemma S, z120 P and z81 Cor. P interfaces. I relied on reviews C–E.
* BANK §§2–5 large sieve, Gallagher (G), Landau–Page and deficiency bookkeeping. I relied on reviews A–D.
* Lane mathematics other than as stated above, and replays other than the two above.
* OPERATIONS quota figures, the strategy-screen claim (no file in `data/z127/xreview/`) and the LIFT recovery, which I could not check from the repository. I also did not check external priority, numerical onsets or the "Export review pending" placeholder (left for the director as instructed).
