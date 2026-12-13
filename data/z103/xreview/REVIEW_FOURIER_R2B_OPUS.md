# Cross-lab hostile review R2b (Claude Opus): z103 `notes/z103/FOURIER.md` §§9–10 at 0a16be139

**Reviewer:** Claude Opus 5.5. This is an audit only; I originated nothing new.

**Assigned material:**
- commit `0a16be139` (R2b);
- diff `git diff d505d69f0 0a16be139`: §0, the new §§9–10, `scripts/z103_fourier_mixed.py` and `data/z103/fourier/mixed.txt`;
- the files were extracted with `git archive` to `/tmp/z103b`.

**Baselines:**
- R1: `70ac7b4b0:data/z103/xreview/REVIEW_FOURIER_OPUS.md` (§§1–6, ACCEPT);
- R2: `dd184a045:data/z103/xreview/REVIEW_FOURIER_R2_OPUS.md` (§§7–8, ACCEPT plus one required §0 wording fix).

**Process limits:** STOP was absent at the start and the end. Only bounded runs were made (`timeout`, `ulimit -v`, one process). Reviewer scripts
are throwaway files in `/tmp/z103b/rev`.

## 0. Verdict

**ACCEPT, with one required wording fix in §0 (plus a stale Review line). I found no mathematical error in §§9–10.**

* **§9** is a valid separation of the *simultaneous* two-shift translated-overlap relaxation from each *single-shift* relaxation, at even
  projective size D=14.
  - Exact upper ν: the upper window is a genuine miss.
  - Each shift alone is feasible together with a lower μ that passes every proper test.
  - Both shifts together are infeasible for every lower probability.
* **§10** is correct:
  - the unbounded family (D=7·2^k);
  - the uniform-average certificate τ(L)E=48<64;
  - the short-ball feasibility (one η with Z=8 on every shift of weight below k/2);
  - the sharp averaging cost E=6Σw_s²;
  - the collapse to a single-window signed energy.
* **Honest limits.** These are stated in the note and confirmed here. In both §9 and §10 the lower box contains the tied divisor
  `L/a≡−a (mod t)`, so a direct search finds the hit. The uniform-average certificate is a single-window energy inequality in disguise. As
  in R2, the separation is between **relaxations**; it is not new detecting power at unprogrammed p.
* **Triage.** METHOD-CX, STATUS delta none (agree).

| item | verdict | how checked |
|---|---|---|
| Z(s), one η for all shifts, the rank-1→PSD relaxation, the alignment lemma (v\|L/C, s²=1 ⇒ all of R aligns), Z(s)=Z(1/s) | correct | re-derived |
| (6) (Cauchy, μ a probability) | correct | re-derived |
| exact upper identity eD′ν_{Iχ}=\|P(χ)\|²/h under projective injectivity | correct | re-derived: f̂′(χ∘π)=2P(χ̄), \|G′\|=2eh |
| τ(L)E test needs no D | correct | uses D≤τ(L) |
| §9 arithmetic (primes, K=acvb, K′=acq, C=ac, residues, orders, −1∉⟨x,y⟩, upper genuine miss mod t′, R fills 8 classes) | correct | independent SymPy |
| §9 E=3, τ(L)E=48<64, DE=42 | correct | explicit characters mod 355 (140 odd χ, 14 fibres of 10) |
| §9 lower μ: positive, capped, moments = array, all 15 proper PSD+leakage tests | correct | float eigenvalues from explicit characters: min eig 3.6e−15; B=1 is the equality |
| §9 single-shift maximum Σ√p\|P\|>8.18 | correct | 8.18116 |
| §9 "(3) passes", "not saturated, E>0", D even so the §3 parity shortcut does not apply | correct | |
| §10 D=7·2^k, every proper subcube injective, leakage zero, every s∈Y paid | correct | model check k=3..6; actual k=3 realisation (68-digit p) |
| §10 two-shift E=3 no longer suffices; uniform-Y gives E=6/2^k, τ(L)E=48 | correct | model check k=3..6 |
| §10 short-ball feasibility (rules 1–3, block cases, coefficient lift) | correct | model check k=3..6: all proper blocks PSD (min eig ≥ −2e−11, float noise); Z=8 on the whole short ball; coefficients within the available size |
| §10 sharp cost E=6Σw² and support thresholds 3·2^k/4 and 21·2^k/32 | correct | random weights k=3..6; mod-7 coefficient argument |
| §10 collapse FP=P_L/2^k | correct | re-derived |
| replay `z103_fourier_mixed.py` | byte-identical to `mixed.txt` | run in 0.15 s |

## 1. §9: the matrix test and (6)

* **One η for all shifts.**
  - Z(s)=½Σ_{g∈G′}f(π(g)s)f′(g). Only inflated characters χ∘π contribute. Each contributes the product of the normalized amplitudes of
    f at χ and of f′ at χ∘π, times χ(s).
  - So a single η_χ serves every s, and |η_χ|²≤μ_χν_{Iχ}.
  - The note's PSD relaxation of the rank-one matrix is exactly this inequality.
* **Forcing.** On a simultaneous miss, each projective upper class g contributes f(π(g)s)f′(g)∈{−1,0,1}.
  - The alignment lemma holds. For d|C the image vd is a lower divisor. Since L′≡L (mod t) and s²=1, (L′/d)·s≡L/(vd), also a lower
    divisor. So all of R gives +1.
  - R={1,a,c,ac,q,aq,cq,acq} fills the 8 upper classes, so Z(1)=Z(y)=8 exactly.
  - Z(s)=Z(1/s) follows from complementing both boxes. ✔
* **(6).** Σw_sZ(s)=√(eDD′)Σ_χη_χF(χ). Then |·|≤Σ√(μν)|F|≤(Σμ)^{1/2}(Σν|F|²)^{1/2}, with Σμ=1. ✔ The inequality is necessary and
  holds even "dropping the local conditions" on μ, as the note says.
* **Upper identity.** f′=±1 exactly on the 16 lifts of the 8 projectively distinct upper divisor classes. So for odd χ,
  f̂′(χ∘π)=2Σ_δ χ̄(δ)=2P(χ̄). With ν=|f̂′|²/(2D′|G′|) and |G′|=e·2h this gives eD′ν=|P|²/h. ✔
  - This is exact *supplied* upper data, as the note states ("upper energy supplied"). It is not a consequence of the upper proper
    inequalities.
* **E.** On χ(y)=1, |P|²=|(1−z)(1−z²)(1−z⁴)|². This equals ∏_{k=1}^6|1−z^k|=7 for z≠1, since {±1,±2,±4}=(ℤ/7)^×, and 0 for z=1.
  E=10·6·7/140=3.
  - Independently: E=3.0000 from explicit characters, and |P|² takes exactly the values {0,7} on that sector. ✔

## 2. §9: separate feasibility (the primal witnesses)

* **Lower support.**
  - After inverting a, the generators are −y·x^{2,1,4} and y. The 16 divisors cover the projective group ⟨x,y⟩ of order 14
    (collision: empty versus full x-subcube, tags 1 versus y).
  - Every proper block is injective.
  - Isolation counts are zero, because the support is the whole projective group.
  - H_q=D for every q, so the upper half of (1) is vacuous. The script checks only the lower PSD+leakage half, which is enough here.
* **Lower μ.**
  - It is p_{ε,j} spread uniformly over the 10 odd characters of each fibre.
  - All p_{ε,j}>0, the sum is 1, and the cap is 1/10.
  - The moments equal the array: checked with explicit characters of (ℤ/355)^× = (ℤ/5)^××(ℤ/71)^×.
  - All 15 proper PSD+leakage matrices pass (independent float eigenvalues; the author's exact Schur complements also pass).
* **Single shift.**
  - The cross constraint per fibre allows absolute coefficient √p|P| after normalization, since n=h/D=10. So max Z(1)=Σ√p|P|=8.18116.
  - Z(y) has the same maximum with phases ε.
  - Scaling η attains 8. Each shift alone is feasible; the pair is not, by (6). ✔
* **(3) passes.** W=|R|=8, and the affinity bound equals max Z/√(eDD′)≥8.18/√(eDD′). ✔
* **Not the §7 mechanism.** No upper singleton is saturated (D′_q=4<8) and ν(inflated)>0. ✔ Not the §3 parity shortcut either: D=14
  is even. ✔
* **But** the lower box actually contains a hit, and it is the tied pair: L/a≡yx⁵≡−a (checked). This is disclosed in §10's last
  paragraph ("one can exhibit a pair in hindsight"). See §4 below.

## 3. §10: unbounded family, short-ball feasibility, cost

* **Realisation.**
  - The argument is fine: m≡1 (mod 4ac) gives t′≡3 (mod 4) and consistency at a,c. m>2ac(ac+1) gives injectivity of the 8 upper
    classes modulo m up to sign. L≡L′ (mod t) since y²=1.
  - I built one **actual** k=3 instance: t=43·5·13·17, ten prime factors, m prime, and a 68-digit prime p≡1 (mod 840) with both
    subboxes paid. In it:
    - D=56, and all 63 proper blocks are injective;
    - the upper box is a genuine miss mod t′;
    - all 8 shifts in Y align on R;
    - L/a≡−a.
* **Proper tests.** The block analysis checks out:
  - restriction to characters trivial on the l selected involutions gives the all-ones tensor factor;
  - the required factor is 8/(7·2^{l+b₀});
  - l=0 is §9;
  - for l≥1 and b₀<3, compressing §9's block (b₀ axes + v) onto the constant v-direction gives exactly the ε=+1 part, i.e. rule 1;
  - for b₀=3 and 1≤l<k, rule 2 gives β(k−l)/k·J, with 2^l(k−l)/k minimized at l=1 (≥4/3 for k≥3), β=17/154≥3/28.

  The case l=0, b₀=3 falls under "l=0 is §9", so the "b₀=3" sentence tacitly assumes l≥1. Optional clarity fix O1.
* **Numerical model check** for k=3,4,5,6, on the abstract group ±⟨x⟩×(𝔽₂)^k with explicit rules 1–3:
  - every proper block passes PSD with zero leakage;
  - the lifted coefficients stay within √mass·|P|;
  - Z=8 on every shift of weight <k/2 (4, 5, 16, 22 shifts respectively);
  - Z(all-ones)=2.29, i.e. the bound fails far out, as it must;
  - E(random w)=6Σw²;
  - E(uniform)=6/2^k and τ(L)E=48 exactly.
* **Cost.** Replace the inverted factor by its conjugate, i.e. use (1−εz)(1−εz²)(1−z⁴). This equals
  1−εz−εz²+z³−z⁴+εz⁵+εz⁶−z⁷. Modulo z⁷−1 the constant term cancels, leaving six coefficients ±1, so the mean of |P|² is 6. Parseval
  on Y then gives E=6Σw². The support thresholds follow by Cauchy. ✔ The statement is correctly scoped to averaging certificates on Y.
* **Collapse.** On χ trivial on Y the factors (1+χ(v_i)) equal 2^k and χ(b)=χ(q). Elsewhere some 1+χ(v_i)=0. So FP=P_L/2^k. ✔ The
  note correctly reads this as "not a new supply theorem".

## 4. What §§9–10 do and do not show (hostile reading)

* The separation is between **relaxations** (single-shift versus simultaneous translated-overlap tests, with exact supplied upper ν). As
  in R2, at these programmed examples the lower window hits through the tied divisor a|C with L/a≡−a, which a direct check exposes.
* The §10 uniform certificate reduces exactly to a single lower-window energy inequality.

Both limits are stated in the closing paragraph of §10. The **§0 Result line does not carry them**, and R2's required §0 scope fix
(`dd184a045` §5) is not applied at 0a16be139. That review was not an ancestor, so this is understandable. The new Result line inherits
the same risk and extends it to §§9–10.

## 5. Fixes

**Required (wording, §0):**
1. Add to the Result line a scope clause along these lines:
   > "both separations are between relaxations at programmed examples whose lower box contains the tied divisor L/a≡−a (§§8, 10); §10's
   > uniform certificate collapses to a single-window energy inequality; no new detection mechanism at unprogrammed p."

   This subsumes R2's required fix.
2. Update the Review line. It currently says "§§7 onward: none". It should read: §§7–8 Opus R2 ACCEPT (`dd184a045`); §§9–10 Opus R2b
   ACCEPT (this file).

**Optional:**
- **O1.** In §10's block analysis, say "if b₀=3 and l≥1 (l=0 is §9), then l<k".
- **O2.** In §9 replay text, note that the upper half of (1) is vacuous here (H_q=D), and that `mixed.py` derives E=3 by the cited root
  identity rather than computing it.
- **O3.** §10 has no replay. A k=3 realisation such as the one in Appendix C could be added.

## Appendix (throwaway reviewer scripts, `/tmp/z103b/rev`, not committed)

- **A. `r9.py`:** SymPy primality and arithmetic; characters of (ℤ/355)^×; fibres, masses, cap, moments; float eigenvalues of all 15
  proper blocks; E and the single-shift maximum.
- **B. `r10.py`:** abstract model for k=3–6; every proper block; Z on Y; coefficient bounds; E identities.
- **C. `r10real.py`:** an actual k=3 prime realisation of §10 and all its arithmetic claims.

All ran in seconds.
