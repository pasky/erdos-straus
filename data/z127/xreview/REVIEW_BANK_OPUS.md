# Hostile cross-model review: z127 BANK (`notes/z127/BANK.md` at `99ac3e9ce`)

Reviewer: Opus (Claude), independent of the Astra author. Scope: BANK §§0–6 in full, read against LEAST at
`745dbcf8b` (§§2–3, 5–7), `H4_NOT_POLYLOG.md` Lemma 7b Input (G) (G0)/(G1), and STATUS §1B/§1D. No changes to the lane
note. The diff `446540a69..99ac3e9ce` adds only `notes/z127/BANK.md`: no lane scripts or data exist to replay.

**Verdict: ACCEPT-WITH-FIXES** for the mathematics (PROVED rel. the stated inputs, ineffective). **Triage
downgrade:** METHOD/DATA, a WAVES line only. Not RECORD, and no STATUS delta (§4). No CLAIMED proof of ES. No major flaw.

## 1. What is claimed, restated

At every large prime `p≡1 (4)` there is a `k≤p^(θ+ε)`, `θ=1/(4√e)`, `k≡3 (4)` (two or three primes, or `k=3` at
`p≡5 (8)`), and a list V of at most 4n primes in `[Y,2Y]`, `Y=(log p)^100`, all dividing `x=(p+k)/4`. Every unit mod k
is `W·∏v^(2j_v)`, where W is a squarefree divisor of x with x's valuation parity on V and `j_v≤exp(O(D))`,
`D=√(log p·log log p)`. At the class −1 this gives a capped packet whose root primes are all in V and whose cap is
`exp(O(D))`.

## 2. Line-by-line check of the main deductions

**§1 packet algebra.** Checked by hand and by replay (§3). If `w≡−1 (k)`, then `y=px(1+w)/k` is an integer and
`1/y+1/z=(1+w)/y=k/(px)=4/p−1/x`. For `l|w`: `l|x` gives `l∤pk`, and `l∤1+w`, so `v_l(y)=v_l(x)`. At `v∈V`, the parity rule
makes `v_v(x/W)` even, so the excess `2j_v−v_v(x/W)` is even: the denominator is a square, coprime to 2p, with
`rad r⊂V⊂` primes of y. The bound `log rad r≤4n·log(2Y)=(400+o(1))L log L/D=(400+o(1))D` is correct.

**The sign identity behind every column computation.** Let p be prime, `p≡1 (4)`, `k≡3 (4)` with `(k,p)=1`, and let r be
a prime dividing x with `r∤k`. Then `(r/k)=(−k/r)=(p/r)=(r/p)`; for `r=2` use `k≡7 (8)⇔p≡1 (8)` when x is even. Every
use in §§4–6 (`(x/q)=−1`, `(x/h)=+1`, `(b/k)=+1`, the ℓ column product −1, the auxiliary-column parities, list letters
positive in §4) is an instance. Replayed (§3).

**§2 bank.** Correct.
* *Collision step.* The products are distinct integers. A difference has `log≤200RD`, hence `O(R)` prime factors above
  `P≥exp(D)`. The collision sum is `O(PN+RN²)=O(RN²)` since `N=R^n≥P`. Markov plus Cauchy gives image size
  `≥P/(RL^30)` outside `O(P/L^30)` primes. We have `R≤e^D+1` (since `log P/n≤D`), and the index bound
  `2RL^30≤exp(2D)` follows.
* *Large sieve.* With `j=⌊2log P/log 2Y⌋` the length is `(2Y)^j≤P²` and the conductors are ≤2P. From
  `Σc_n²≤j!M^j` the bad count is `O(P²)(jY^.2/M)^j`. Here `jY^.2/M≪L Y^(−.8)=Y^(−.79)` and
  `j log Y=(2−o(1))log P` (because `log Y/log P≤100 log L/D→0`), so the bad count is `P^(.46+o(1))≤P^.8`.
* *Index-killing draws.* The bound `≤(1/l+Y^(−.1))^n` is correct, using all `χ^i`, `1≤i<l`. There are `O(D)` primes l
  dividing the index. Since `n≍√(L/log L)≫log L`, `L^25·D·.51^n=o(1/L)`, which survives Markov and the union over the
  `O(L)` dyads and the banks. Repeats: `(4n)²/M=o(1)`.
* *Property 2.* The shortest-path disjoint-ball diameter bound is valid. This is the same argument as LEAST §7 and is
  not re-derived from CAP_TO_ZERO.

**§3 primes in progressions.** Correct relative to (G). The exceptional criterion `1−β<1/(κ_G log U)` with
`U=exp(C₀D)` gives `(1−β)log X<C/(κ_G C₀)`. So (G1)'s prefactor is `O(C/C₀)` against `exp(−C/C₀)`, and the needed
`U^(6c)≤X` holds for `C≥6cC₀`. The exceptional term `−ψ(a)·(−X^β/β)` is favourable exactly on `ψ(a)=−1`, and the
induced→primitive correction is negligible since `m<X^.1`.
* *Deficiency count.* `O(φ(m)·log X/L^25)=O(φ(m)L^(−24))` is correct.
* *B(t), first estimate.* Correct: Brun–Titchmarsh with `Σ_(s>T)1/s²≍1/(T log T)`; the tail `s>√P` contributes
  `O(√P)`.
* *B(t), second estimate.* Correct: Brun–Titchmarsh at modulus `ms≤X^.6`. The `s>√X` term is `O(√X log q/log X)`,
  negligible against `X^.9`.

**§4 large ℓ.**
* *Burgess mass.* LEAST §2's argument does not need `q≥p^κ`: every negative prime is `≥ℓ` automatically. The remark
  "no fixed lower power" is correct.
* *Discards.* Each cost was checked:
  * banks: `O(L^(−24))`;
  * `q≡1` mod a prime of F: `O(n log L/Y)`;
  * B(q): `O(log L/(T log T))=O(1/log₃p)`, which is o(1) but only just;
  * deficiency: `O(U L^(−24)log L)`. The map `q↦−p/q mod F` is bijective on units, and Brun–Titchmarsh mod F needs
    `q≥X³≥F²`, i.e. A≥267, covered by "large A".
* *ψ handling.* Correct. Odd real primitive conductors are squarefree, so a conductor dividing both `UF₁` and `UF₂` with
  `F₁,F₂` coprime divides U. Its largest odd prime tends to infinity (fixed real characters have no zeros tending to 1).
* *Sign table.* `x:(−,+)`, `b:(−,−)` and list letters `(s,s)`. The four W's of §6 (the kernel, the kernel toggling b,
  the V part, the V part times b) have sign vectors `(−,+),(+,−),(s,s),(−s,−s)`: all four. b divides x because F
  contains both banks.
* *Coprimality of `(q−1)/2,(h−1)/2`.* Checked prime by prime:
  * at 2, `h≡−q (4)`;
  * at `s≤T`, h avoids 1;
  * at `s|F`, `q≢1` is discarded;
  * for other s, the §3 avoidance.

**§5 small ℓ.**
* `m=lcm(U,ℓ)F` gives `m|4x`, so ℓ and 7, 11, 13 (all ≤T eventually) divide x.
* The ℓ column has product −1. Adjusting each odd-weight auxiliary column by the ℓ column and prescribing its first
  `j−1` bits gives a basis of the even hyperplane, plus ℓ for the odd part: a full basis. "Avoid 1" never blocks a
  prescribed sign at `r≥5`. At `ℓ=3` the ℓ bits are forced, but known, which is harmless.
* At `d=ℓ` (only if `ℓ>13`, since `d→∞`) the auxiliary columns have even weight and need no ℓ bits. There is no
  circularity, as stated.
* *Parity of j.* The rule `ψ(−p)=(−1)^j` with the last `ψ(t_j)=−1` automatically is correct.
* *Square orders.* For `j=3` all three are odd. For `j=2` one is even and one odd. Small and m-primes are handled by
  avoid-1 in all but the last position, the rest by §3.
* *Class probability.* `O(φ(U)/φ(m))`, using `∏_(s|F)(s−1)/(s−2)=exp(O(n/Y))`. This is correct **provided ℓ∤F**; see
  fix F1.

**§6.**
* *§5 branch.* Reducing exponents mod `|G²|≤k=exp(O(D))` suffices. Property 2 is not even needed there.
* *§4 branch.* The cube image has size `≥(q−1)/2` in `|G²|=(q−1)(h−1)/4`, so the diameter is `O(h)=exp(O(AD))`.
  Exponents `exp(O(D))` with absolute constants: correct.
* *Joint coverage.* Uses the elementary lemma: a subgroup of a product of cyclic groups of pairwise coprime orders
  that surjects onto each factor is everything. Correct, and replayed.

**"Limit" paragraph.** Correct and fair: x has `p^(o(1))` divisors, so no fixed-power box can cover `(ℤ/k)^×` at
polynomial k.

**Main stress points tried, none of which breaks the argument:**
* lists chosen before q, h and the t_i (they are);
* ψ fixed before the list (it is, since it depends only on `U=exp(C₀D)`);
* different ψ in §4 vs §5 (separate cases, each with its own `C₀`);
* a 2-part of the ψ conductor equal to 8 (it then does not divide m, so it is irrelevant);
* ℓ or d among the auxiliary primes (handled for large p);
* `t_i|x` (impossible, since then `t_i|p`);
* `h=q` or h a list prime (sizes);
* the last position's ψ value (automatic);
* the Gallagher range `U^(6c)≤X`.

## 3. Independent replay (scratch `mktemp -d`, uv + sympy, `ulimit -v 2000000`, one process, 29 s)

The script is `replay_final.py` in the scratch directory and is not committed. It checks only the algebraic core:
1. **Sign identity** `(r/k)=(r/p)`: 8,341 instances over random primes `p≡1 (4)` in `[10⁴,10⁶)`, all `k≡3 (4)` with
   `(k,p)=1` and all primes `r|x`, `r∤k`. 0 failures.
2. **Joint-coverage lemma and sign criterion.** 177 random windows `k=t₁t₂` with `t₁≡3`, `t₂≡1 (4)`, coprime half-orders,
   `p≡1 (8)`, `p<2·10⁶`, in which the odd primes of x project onto both local square groups:
   * squares of those primes generate `G²` in all 177 cases (0 failures);
   * "the primes of x generate G" coincided exactly with "their sign vectors span `(ℤ/2)²`" (0 mismatches).
3. **Packet replay.** In 41 of these windows the script built `w=W∏v^(2j)≡−1` under the parity rule and checked with
   Fractions:
   * `4/p=1/x+1/y+1/z` with y integral;
   * `den z=r²` with `(r,2p)=1` and `rad r|y`.

   0 failures.

**Not checked:**
* the analytic inputs (Gallagher (G) and its κ_G repair are inherited from H4/OMEGA9; Burgess/Mertens through LEAST §2
  are reviewed separately);
* the constants in Brun–Titchmarsh;
* any explicit onset or numerical instance of the asymptotic construction (infeasible at these scales);
* priority;
* the LEAST §§5–8 content beyond the comparison of caps.

## 4. Triage and STATUS: why not RECORD

* **K_gen and K_sub do not change.** Both are already `≪_ε p^(θ+ε)` from LEAST, effectively. BANK reaches the same
  exponent, ineffectively, for the stronger property "index 1".
* **"Full unit generation" is neither a STATUS quantity nor a target.** ES needs only `−1∈H`, and odd index (LEAST)
  already gives that. The note's own Limit paragraph says full coverage is not a route to cap 0.
* **The packet is not a cap record.**
  * BANK's cap `exp(O(√(log p log log p)))` is the old z75/z81/z83 pointwise scale. It is far weaker than LEAST §5's
    `log(1+cap)≪(log log p)^C` in the same Burgess window and than z85 A's polylog log-cap.
  * BANK's root-support control ("≤4n primes below `2(log p)^100`") is weaker than the root 1 or prime power of
    z81/z85 (with other shifts), and not comparable with SYNTHETIC P's three root primes.
  * No listed row is improved.
* **The STATUS test.** A number theorist reading only STATUS would miss nothing without this item. Recommend a WAVES
  line only. If the director still wants the qualifier in the LEAST row, it must say **ineffective** next to LEAST's
  *effective* bound. Otherwise the clause would be misread as part of that effective statement.

## 5. Required fixes by location

* **F1 (§5, substantive but trivial to repair).** §2 excludes "any one specified prime", but only §4 says which
  (ℓ). In §5 ℓ can lie in `[Y,2Y]` (`ℓ≤X³` allows `ℓ≍(log p)^100`). If ℓ were a list letter, three things would go
  wrong:
  * ℓ's parity in W would be forced, so it could not serve as the free sign letter;
  * at `ℓ>13` the auxiliary columns all have even weight, so half the sign classes would be lost;
  * `φ(lcm(U,ℓ)F)` would double-count ℓ.

  Fix: "Use §2 excluding ℓ" in §5 too, or exclude ℓ once in §2.
* **F2 (§0 Triage and STATUS delta).** Change to METHOD/DATA, WAVES-only (§4). If any qualifier is kept: say
  "primes `p≡1 (4)`", "ineffective", and "same exponent as LEAST, no new bound".
* **F3 (§0 Scope).** State the cap explicitly as `exp(O(√(log p·log log p)))`. Say it is no better than the
  z75/z83 pointwise rate and worse than LEAST §5 and z85 A, so the packet is not a cap record. "Subpower" in the
  Result line is correct but undersells how weak this is.
* **F4 (§0 Scope).** At `p≡5 (8)` the theorem is the classical `k=3` identity (integral ES). The content is at
  `p≡1 (8)`, since §4 can only occur there because ℓ=2 otherwise.
* **F5 (notation, §§1, 4).** V denotes both the 4n-prime list (product F, all dividing x) and, in §4, only its first
  bank. Use distinct symbols: for example Λ=list, F=∏Λ, V⊂Λ the root list.
* **F6 (§0 Label).** Point to H4_NOT_POLYLOG Lemma 7b "Input (G)" (G0)/(G1), which sit just above (20), and its
  Montgomery–Vaughan draft/κ_G-repair provenance. Add "fixed-AP PNT / no zeros near 1 for bounded real conductors"
  for the claim that the conductor tends to infinity. Note the dependence on LEAST at `745dbcf8b`, which is not yet
  exported.
* **F7 (§5 wording, optional).** The "In detail, when d belongs to U and ℓ>T…" sentence is garbled. State the order
  of choices: the U-residues, then the ℓ signs (or the ψ-forced ones when d=ℓ), then the auxiliary columns, then d,
  then the uniform F-residues.

With F1 applied, I see no gap in §§1–6 relative to the stated inputs.
