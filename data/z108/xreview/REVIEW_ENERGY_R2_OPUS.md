# R2 hostile cross-lab review: `notes/z108/ENERGY.md` at ec8ea221e (2026-12-15)

Reviewer: Claude Opus 5.5. This is an addendum to `REVIEW_ENERGY_OPUS.md`, my R1 review of 6869f0d8b.

* Scope: the full diff `6869f0d8b..ec8ea221e`, covering §0, §§1–6 edits and the new §§7–10. §5 is unchanged.
* Replay: `REVIEW_ENERGY_R2_OPUS_replay.py` → `…_replay.txt`, ordinary arithmetic only.

**Verdict: ACCEPT WITH FIXES.** All R1 MUST fixes are applied correctly. I found no mathematical error in §§7–9.
* One MUST is a scope disclosure about the `b=2` modulus.
* There are two small wording fixes.
* There is no ES or large-prime claim.

## 1. R1 corrections — verified

|R1 item|status|
|---|---|
|MUST 1: no new ES coverage, onset, rate|**Done, correct.** §0 and §6 now state this. The onset proof `A^r≤x≤2An ⇒ log n≥(r−2)log 2≈1.6·10²²` is correct and does not depend on the choice of curve; replay confirms it. The claim that the R1 code has *a* bad minimum at every `n≡1 (24)` below `exp(10²¹)` is also correct. I checked the three `t` cases using `A≥t⁴+2` (from `t⁴≤j≤A−2`) and `M=2bA+1`: with `t<729`, `3^6<6A+1`, and with `t<5^8`, `5^8<10A+1`. The note rightly says this is not "every minimum bad". **Rate** `≍(logloglog N)^{−1/2}`: both directions are correct. Siegel–Walfisz applies because the modulus is `exp(O(T))=(log N)^{o(1)}`.|
|MUST 2: attribution|**Done.** Davis (1973), D'Aquino and z83 `BCM_TS_LDIV` (G) are cited, plus Gauss's congruence by name. The novelty claim is correctly limited to the composition.|
|countdown → Assessment; F1 squares; `4·7^k−3` with `k≥1`|**Done.**|

## 2. New claims (§§6–10)

|claim|verdict|
|---|---|
|§7 positive: under (7) for some `j`, every minimum in **any** DOR `R⊇B` succeeds at test-passing `n∈B`|**ACCEPT.** Checked step by step below.|
|§7 genus corollary (total genus `<s` ⇒ (7))|**ACCEPT** (standard facts). Points:<br>• Rational varieties give constant maps to `E`.<br>• Albanese/Jacobian functoriality works without `K`-points: `π_*π^*=[deg]`.<br>• Rigidity of Hom under regular extensions.<br>• Poincaré reducibility.<br>• `E_j` pairwise nonisogenous over `ℚ` because their bad-reduction sets differ. `v_p(Δ)=6` at the fresh `p` gives a minimal model there, and the other curves have good reduction at `p`.<br>• Over `K`, nonisogeny follows from `K∩ℚ̄=ℚ` (true arithmetic) or from transfer per degree, as the note says.<br>• `(du,d²)` lies on `y²=x³−2d³` with `d=u³−2`.|
|§8 frame lemma|**ACCEPT.** Checked:<br>• `L_i=x_i^*O(−1)=O(−2[−iG])`.<br>• Transition `λ'=λ/g`, `w=gα+g²w'`, and `h'+w'e'=g^{-1}(h+we)`.<br>• The top coefficient is a section of a bundle of degree twice the weight.<br>• At weight 0 there is a nontrivial class `2k([0]−[−G])` unless `k=0`, since `G` is nontorsion.<br>• For `q≠0`, the subleading coefficient defines a splitting `h+w⁰e`, a nonzero section of `L_i^{⊕2}` (degree −2), which is impossible.<br>• `b_i²y_i` is regular by pole orders 2 and 3.|
|§9 deterministic `M` and residue|**ACCEPT** (replay, `9≤A<20000`). `M` is an odd multiple of 9 in `[A,4A+1]`. `c−1≡7 (9)` gives `c−1≡1 (3)`, hence `c−1≡1` or `4 (6)` depending on parity. So `2^{c−1}≡2` or `7 (9)`, of order 6 or 3 respectively; either way `3 | ord_M(2^{c−1})`. An order-3 twist gives `r≢32` with `r³≡32³`, so `r>t` once `M>t³+32³`.|
|§9 gap proof (`R` is a DOR)|**ACCEPT.** Checked:<br>• The conjugation symmetry is valid at the level of the abstract tensor algebra, with frames independent of `Z` before substituting `λ=ρZ`. This is the right order, since frame generators are *not* invariant under `Z_j↦Z_j^{-1}` after substitution.<br>• Only the highest active `√D_j` needs to be moved, and some Galois element does so.<br>• Norm bound in Case 2.<br>• Generic residues of `P,ρ,σ` over `k_F` prevent leading cancellation.<br>• Lex-positivity follows by iterating §8 from the top link down, using the base-changed lemma over the function field of the remaining frames.<br>• Constants land in `B` by specializing at the tall `B`-Pell points and at rational points carrying primitive integral frames (`b²y=ec`).|
|§9 prime ideal, `Frac R` purely transcendental over the product of `s` curves|**ACCEPT.** Flatness over `ℤ` holds, and `B/nB` is a characteristic-0 (pseudofinite) field. The genus-`s` example matches the `<s` positive bound exactly.|
|§10 decision text|**ACCEPT.** The scope is honest: no uniform adversary, and no all-input success.|

**Details checked for the §7 positive proof:**
* Primitive coordinates of old points are old, by mutual divisibility through the two rows; positive units in a DOR are 1.
* Old-height Pell units are old. The quotient `η=εε₀^{-1}` has `R`-coordinates, `y'≥1` forces `η≥a+√D`, and only a standard number of divisions is needed; no integer part in `R` is used.
* Bracket ratio `H(P')/H(P)≤A^J` by transfer, so every bracketed Pell point is old.
* Indices are made old through the `b=1` certificates, the root lock and `t^i`-first.
* No bracket-failure fault is possible for any old `P`: `max_± ĥ(P±G)−ĥ(P)≥ĥ(G)`, uniformly including `O`.
* With all run data old, faults and endpoints transfer from `B`.

## 3. Fixes

**MUST (scope disclosure).** The §9 attack is proved only for the §7 codes using the special `b=2` modulus `M=9(2⌊A/18⌋+3)`.
* That convention exists to make the order-3 residue argument work.
* The §7 *positive* theorem holds equally for the canonical deterministic `M=2bA+1=4A+1`, and for that code §9 is **not** proved.
* Replay: for `9≤A<20000`, `2^{c−1}≡1 (4A+1)` in 15 cases. There the false residue through `B`-power congruence classes collapses to 32.
* An attacker can probably avoid such `A` by choosing `n`, but this is unproved.
* Proposed wording for §0 and §9: "defeats each finite linkage **with the §7 modulus convention at `b=2`**; for `M=2bA+1` the §9 residue step is not proved."

**SHOULD (wording).**
1. §5 says `B/nB` has "odd characteristic", but as a ring it has characteristic 0 because `n` is infinite. §9 says this correctly. The §5 argument is unaffected, since it needs only `2` invertible and `D≠0`.
2. Update the §0 Review line to cite this R2 report (`REVIEW_ENERGY_R2_OPUS.md`) and its verdict.

## 4. Coverage

**Covered:**
* every changed line of `ENERGY.md` (the script is unchanged);
* the proofs of §§6–9, re-derived by hand;
* replay of the §9 modulus/residue arithmetic and the §6 onset.

**Not re-audited:**
* the z105 compiler, and the z78 §9 duplication resultant for general `d`;
* the group-law open test in (8) written with `b²y`, accepted as a polynomial identity;
* the totality of the bracket search in `U`, accepted at sketch level;
* the original literature.
