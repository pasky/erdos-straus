# Hostile cross-lab review of z135 STEEP (`notes/z135/STEEP.md` at 64db28e9c), by Opus

Reviewer: Claude Opus (author: GPT Astra). Read the note at 64db28e9c. The diff f5a0ead89..64db28e9c touches only that
note: there are no scripts or data, so nothing could be replayed. The checks below are by hand, plus one sympy script
(<1 s, one process, mktemp scratch) for the corner identities and the exponent arithmetic.

**Verdict: ACCEPT-WITH-FIXES.** I found no substantive flaw in the main theorem; every deduction I traced holds. The
fixes concern scope, wording and one under-written case analysis. I agree with the triage BARRIER-SCOPED and with
STATUS delta none. Nothing here is a CLAIMED proof of ES; this is a method obstruction only.

## 1. What I checked, line by line

* **Payments (§1).** I verified by substitution: X face `N,pAUt,pAVt` gives `R/(pN)`, and so does `N,pAUt,AVt` with
  `t=(pU+V)/R`; Y face `AUt,pN,AVt` gives `R/N`. If (1) holds, the ratios `r/s` (sign −) or `rs/M` (sign +) are `≡−1`
  and their reduced costs divide `B(M)B(r)B(s)|Z`. ✓.
* **Link ⇒ `(−ℓ/R)=1`.** `(ℓ/R)=(−1/ℓ)(R/ℓ)=(−R/ℓ)` because `R≡3 (4)`. The link gives `−R≡p` (X) or `≡1/p` (Y) mod ℓ,
  so the symbol equals `(p/ℓ)=−1`. R is a prime power with an odd exponent, and Hensel lifts. ✓. `R=ℓ^e` is impossible
  because `(R,N)=1`. ✓.
* **Population (§2).** `W=e^{θ(ℓ)}≤X^{2·10⁻⁵(1+o(1))}`. The total GRH error is `X^{.50003+o(1)}`. ✓.
  ★: `4VJ−1−V=Vf−1=p`, and `4/n=1/(abc)+1/(bcn)+1/(acn)` holds when `n=4abc−a−b`. The mean is
  `∑_{L²<f≤L⁴,f≡3(4)}1/f→(log 2)/2`, and `f>ℓ` keeps f coprime to W. ✓. Discarding `R≤ℓ` costs `O(1/log ℓ)`. ✓.
* **(5) and its proof.**
  * The local density `(q−1)/(2q)·(1−(1−θ₀)c_q/(q−1))` is correct. Combined with the CRT part for `q|P` (`c_q/2`), it
    gives the tilt `exp((mθ₀−1)J_R)`. The "−1" is the population normalisation; I rederived it as
    `∏(1+(mθ₀−1)c_q/q)/∏(1+(mθ₀−1)/q)`.
  * For the H-sieve exponent `L^{θ−2}w^{θ₀−θ}` I recomputed the three Mertens ranges `q<ℓ`, `ℓ<q≤T` and `T<q≤X^{.001}`.
    There is no stray power of w. ✓.
  * The randomised H-weight trick is correct: `E_S 1[no q∈S divides H]=∏_{q|H}v_q`, and averaging the dimension-≤2
    upper bounds gives `∏(1−(2−v_q)/q)`.
  * Shiu applies: `R≤U^{.25}` and the prime-power values are bounded. The dyad sum gives `L^θ w^{θ₀−θ}e^{θ₀J_R}/R`. ✓.
* **Rank (§4).**
  * The only collinear triples among the seven plane points are `ABG, CDG, EFG, CEB, DFA`. I checked all pairs, and
    none extends to four. ✓.
  * The class count `O(R^{m−rank})` follows from the Smith form in the cyclic unit group. ✓.
  * I rederived **every** expression in the three-long list, in both two-long Y tables (I: 6 pairs; `AB≤T`: 10 pairs)
    and in the X two-long lists, including p in A or C and the translated rank-one sets `CDG; DE; DF` for p in C. All are
    correct and nonzero as stated: either a factor 4 against ±1, or distinctness of the roots in I and in unrestricted III.
* **Hölder (9).**
  * `S≥v(d)` on a hit. The allocation `m^{ω}θ^{ω}=m^{uω}` is valid, and so is the class-sum normalisation in the second
    moment (Y's product condition is automatic).
  * Numbers replayed: `5^.15−2+.70·1.03=−.00595`, `5^.75−2−.5·2.7=−.00630`, `7^.014−2+.972·1.0001=−.00029`,
    `3^.5−2=−.268`, `4^.15−2+.7·1.03=−.048`.
  * For m=5, k=2 the true positive window of the bound is `a∈[1.039,2.687]`, which lies inside the claimed `(1.03,2.7)`.
    §7's value at `a=1.8` is .236. ✓.
* **The four-long saddle (the sharpest claim).**
  * (10) and (11) follow from (5) and (6), with `6θ₀=6^u` and weights `6^u/4∈[.6,.62]`. The fill-in with
    `w^{θ₀}e^{θ₀J_R}≥e^{−O(1)}` is correct.
  * The Taylor choice of u gives `≤−.3x²` for `x=|a−a₀|≤.05` and `≤−.015x` beyond. The bounds `6^u−4^u≤.466` and
    `|∂²|≤3.9` hold.
  * (12):
    * the 100th moment majorisation is valid for `q>400`;
    * `R↦(−R/d)` is a nonprincipal character mod squarefree `d>1`;
    * the d≤√Q rounding term is `Q^{.5+o(1)}`;
    * the Rankin tail tends to 0;
    * Hölder with `Q/log Q` prime powers gives `Qw^{−.98}`. ✓.
  * Total: `w^{.47−.98}·O(√w)=O(w^{−.01})`. ✓.
  * I also checked independently, with a large-deviation heuristic in `ω(N_R)` and independent `N_R` across R, that the
    exponent at `a=ln 4` is **genuinely 0**, not just a weakness of Hölder. The saddle is real. The result therefore
    hinges exactly on the `w^{−.51}` gain (the prime-power density of R and the θ₀/θ split), and the note correctly says
    so.
* **Repeats (§5).** I checked all of these:
  * `r=s` forces `ε=+`;
  * p cannot enter the roots;
  * the `n²|N` class counting and the tails `L^{1+K−4K}` and `X^{.9}L^K`.
* **Tail (§6).**
  * `R≤p²+1` in Y: `k≤p` and `4A′Ut=p+k`. ✓.
  * Y-I savings `Q²` and `Q^{.5}`. Y small-M:
    * at three large slots, only CDG and EFG can be deficient;
    * otherwise the two largest give `Q^{1.005}`, with the second ≥`Q^{.499}`, so clipping is harmless;
    * in the corner the largest slot is ≤`Q^{.506}`.
  * Corner: sympy confirms `nF=BCi+εDj` and `nE=Cj−εADi`, and that
    `n²(4A²D²GF²+ε)−(S+UC)=4A²BD²Gi²(BC²+AD²)` (≡0 mod R). The sign argument for `BS²+AD²U²>0` holds when `i=0` or
    `j=0`. The product of the three larger root slots is ≥`Q^{1.118}`. ✓.
  * Population payment: H≥`X^{.14}`, which is ≫`RW` for `Q≤X^{.01}`. The `2^{ω}` means are handled by the divisor bound
    or by Shiu. The margin `Q^{−.005}≤L^{−500(b+1)}` beats `L^{15}`. ✓.

## 2. Required fixes, by location

1. **§0 Scope (substantive scope gap).** State explicitly that the population consists only of primes whose least
   quadratic nonresidue (QNR) is `ℓ≍10⁻⁵ log p`, a subpopulation of relative density `2^{−π(ℓ)}=X^{−o(1)}`. The proof
   uses `1/ℓ≍1/L` essentially: at bounded ℓ the m=4 exponent at u=½ is +1, not 0. **Nothing** is claimed for typical p,
   i.e. small ℓ. Without this, a reader of the least-nonresidue proposal could misread the result as a uniform no-go.
2. **§0 Label/Scope.** Add that the result is purely asymptotic:
   * the o(1) decays like `(log log log X)^{−.01}`;
   * (12)'s Rankin step needs `(log Q)^{10⁻⁴}≫10³ log log Q`.

   So there is no finite-range consequence, and no computation can falsify or support it.
3. **§0 Result.** Replace "narrow range of R" with "the polylogarithmic window `L^{1.03}<R<L^{2.7}`". Define "hard
   primes", or drop the term (the population is `p≡1 (840)`).
4. **§6 X face.** "Some nonzero column has size ≫Q^.3…" is too terse. Spell out the rule: the saved column must lie
   outside the expression that fixes R, and the choice depends on the >Q set S. Example for p in C:
   * S⊆{C,G}: use `BE²+AF²` and save from S;
   * S⊆{D} or S=∅: use DE or DF according to the larger of E and F.

   For p in A in I:
   * S≠∅: use `C−εE` and save from S;
   * S=∅: use `4A²G+ε` and save the larger of C and E.

   I checked that every case closes. The text should show it.
5. **§1 Theorem.** §6 actually proves items 1–2 at **all** prime powers `R>L^K`, linked or not. Say so, or say that
   "linked" is needed only for `R≤L^K`. Item 3 is only for linked `R≤L^{1.0001}`; the current wording is fine but should
   note that item 3 does not use §6.
6. **F1 screen line.** The wording is cryptic; rephrase it.

## 3. Not checked

* Shiu's and Selberg's theorems: I read them only at the level of their hypotheses. I did not re-derive the sieve
  remainder (`∑3^ω2^ω` up to `X^{.04}`) beyond its order of magnitude.
* The GRH prime-counting error over all classes of W: order of magnitude only.
* Whether ★ is in the campaign's ★ convention.
* The cross-references VEER §6–7, FALL, DASH and CONTRARY, and the parent's original proposal.
* z84's Lean-GRH provenance: I accepted it as the campaign convention.
* §6's three-large-slot rank claims for Y small M: checked by collinearity only, not by an explicit basis choice in every
  sub-case.
* §6 X with p in D, E or F: I took the reduction by inversion and swapping on trust.
* No numerical census: none is meaningful, given fix 2.

Triage: BARRIER-SCOPED (FRONTIER §6 one line). STATUS delta: none.
