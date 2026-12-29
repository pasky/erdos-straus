# REVIEW_PACK_OPUSC — independent hostile review of `notes/z129/PACK.md` at `66a562316`

Reviewer: Claude Opus (author lab: Astra/GPT → cross-lab). Scope pinned to `git show 66a562316:notes/z129/PACK.md`
(only lane file in `5daeea37d..66a562316` besides the director's `PIVOTS.md`, not reviewed; no scripts or data in the range).
Dependency read: `git show 397dfcfb6:notes/z129/RELAY.md` §§1–4 (template (5), §2 harmonic/BV machinery, §3 disjointness).
I did not review the later main commit `a2adea26c` ("PACK: deduce sharp adversarial prime-avoidance exponent").

**Verdict: ACCEPT-WITH-FIXES** (all fixes are statement, scope or label fixes; I found no mathematical gap in §§1–3).
**Triage: RECORD-minor (repository comparison).** The count `(log p)^{3−o(1)}` already follows from RELAY §4 plus SCARCITY §2
(see F5). The new content is that the triples are squarefree and rough and have pairwise disjoint supports. No CLAIMED proof of ES; no major flaw.

## 1. What was checked, line by line

**Arithmetic of (1)** (by hand, plus a replay). `Cm=pj+d` is equivalent to `1/x+1/y+1/z=4/p`. `4gd(pj+d)≡p(m+1)−p≡0 (m)` and `(m,4gd)=1`
give integrality. `4x=p+k`. `C` is odd because `pj+d` is odd (`j` even, `d,p` odd). `v₂(y)=v₂(z)=1` because `j≡2 (4)`. `p∤C` since otherwise `p|d`.
`y<z⇔C>d`. `m=4y/p−1`, and `r` is the unique prime factor `>Z` of `m`, so distinct `r` give distinct triples. Disjointness at a fixed `r`:
`4gd²<r` fixes `gd²`, its squarefree kernel is `g` (g squarefree), so `d` follows, and `s<4gd` with `sr≡−1 (4gd)` fixes `s`. All correct.
Size checks at `Z=H^c`: `Z^{100}=H^{.001}<p`, `j<Z³<p` and `C<p`. All correct.

**Squarefree in every slot.** You need `gdjC` squarefree, `p∤gdjC` and `v₂(j)=1`. Every pairwise overlap is covered by §3:
* `g–d`, `g–j`, `d–j` and `l²|A` are covered by the "squares in A" case;
* `C–j` forces `l|d`, which is an A-square;
* `C–g` and `C–d` (`l|A` gives `l∤m`) are covered by the "common prime of A and C" case;
* `l²|C` (including `l|m`, e.g. `l=r`) is covered by the square-in-C case, using one class mod `l^{2+v_l(m)}`.

Odd primes `≤Y` are excluded by the sieve. At 3 the mod-3 condition makes C automatically 3-free; I checked this below. Correct.

**Collision cases at large primes (§3).**
* **A–A′.** This is index-only. The expected count is at most `Λ_base · O(U) · sup(3) ≪ U^{10}V^{O(1)}/Y`.
  It uses the conditional independence of private digits at `r′≠r`; same-`r` pairs are incompatible. I verified (3):
  * l|g: one class mod `sl`, harmonic `L/(sl)+O(Z^{−.01})`;
  * l|j: step `sl`, `1/r=s/(4gdj−1)` gives `(1/l+s/R)/(gd)` per dyad, with `R≥Z^{.95}`;
  * l|d: trivial.

  The `U^6` is generous; `U^4V^{O(1)}` suffices.
* **A–C′.** Since `l|A` forces `l∤m`, we have `v_l([m,m′])=v_l(m′)`. So `l|C′` is a genuinely new digit mod `l^{1+v_l(m′)}`, costing `1/l`.
  This holds even when `l=r′` or `l|s′`; that is the "accidental coincidence" the director flagged, and it is handled. If `l|j′`, then `l|C′` forces `l|d′`, which is an A′-square.
* **C–C′.** Eliminating p gives `l | dj′−d′j`. When this is nonzero, it leaves `O(U/V)` candidates `>Y` that depend on the indices only. Taking the digit on the side with the larger `v_l(m)` is exactly what makes the extra
  digit lie beyond the lcm modulus, so the factor `1/l` is genuine. When `dj′=d′j`, each `(g′,d′,s′)` has at most one `j′`, so the companion mass is `≤Z^{.042−1}`.
  Correct.
* **Rounding.** At most `Z^{4.1}` index pairs, each costing `1/H`; the square-in-C sum costs `Z^{2.042}·√H/H`. All `o(1/U)`. Correct.

**Conditional uniform bounds (§1).**
* **Upper bound (2).** For fixed d,s, g lies in one class mod s, giving `L/s`; then BT gives `1/φ(4gd)`. This yields `≪L³V`.
  It is uniform in the digits **provided g,d,s stay pairwise coprime** (F4).
* **Lower bound.** d and s each have rough mass `≍_K L/V`, and g has mass `L/(sV)`. For the j classes at `l≥5`, a unit r gives a bijection onto `j≠1/(4gd)`, and excluding
  `0` and `−d/p` leaves `1−2/(l−1)`, so the product is `≫_K V^{−2}`.
  * **Mod-3 coincidence.** `p+4gd²≡0 (3)` implies `−d/p≡1/(4gd) (3)`. I checked this exhaustively over the units mod 3.
  * **Bonferroni truncation.** The order is `≈100V` and the density sum is `O(log(KV))`. The tail `(O(log V))^{k}/k!≤U^{−100}` holds eventually. The moduli `a≤exp(O_K(V²))=Z^{o(1)}` because `Z=H^c`.
  * **BV bookkeeping.** `q=16gda≤Z^{.041}`. The `T(q)` bound and the Cauchy step with BV are correct. The `F⁴` step fixes g mod `w=lcm(s_i)≤Z^{.008}<Z^{.01}`, so the progression error is harmless.
    `Σ_w τ(w)^4/w` is polylogarithmic.

**Transfer (§2).** The key point holds. The four-term signed expansion is bracketed, the Bonferroni gap is controlled conditionally on the s and private congruences (all s-primes are `>Y`, and `r>Z`), and the
base weights satisfy `E N_base²≪U^6V^{O(1)}`. The transfer error is `Z^{11+o(1)}/H`.
`E_CRT(N−Λ)²=E Var(N|small)≤EΛ` holds because the events at distinct `r` are independent, and same-`r` covariances are `−1/r²≤0`. Then Chebyshev on the primes leaves
`O(HV^{3B}/U³)=o(π(H))` exceptions. Correct.

**Screens.** F1: with `n=t²` and `m=4g(dj)−1`, `(−g/m)=−1` by reciprocity, so `m∤t²+4gd²`. I checked this numerically. F2–F4 are adequate.

## 2. Replays (one process, `ulimit -v 2000000`, `timeout 80`, `mktemp -d` scratch, <2 s)
Toy parameters (ranges ignored; `g∈{1,5,…,13}`, `d≤17`, `j≡2 (4)` up to 198), with p prime `≡−4gd² (m)`.
* **Exact `Fraction` check** of `4/p=1/x+1/y+1/z`, `4x=p+k`, C odd, `x<p<y` and `(C>d)⇔(y<z)`: 1290 instances, all pass.
* **Mod-3 coincidence:** exhaustive, passes.
* **F1 Jacobi `(−g/m)=−1`:** `g≤21`, `dj<50`, all pass.

## 3. Required fixes (by location)
* **F1 (§0 Result / STATUS delta).** "There are `(log p)^{3+o(1)}` … solutions" reads as an asymptotic. State it as **at least `(log p)^{3−o(1)}`**,
  and say that the exponent 3 is sharp even for all Type II solutions.
  Optionally quantify the exceptions: `O(π(H)V^{3B}/U²)` plus `O(π(H)U^{11−K}V^{O(1)})`.
* **F2 (§0 Label, §1).** PACK uses `Z=H^c`, but RELAY §2 is stated at `Z=exp(U^{(1+α)/4})`. Say explicitly that only the scale-free parts are reused:
  * the template (5) with `h=1`;
  * the BV range `q≤Z^{.11}`;
  * the BT and Mertens steps, with `p>Z^{100}`.

  Say also that (2) is re-proved here, with a new Bonferroni sieve because the primorial `∏_{l≤Y}l` is huge. Nothing in RELAY §3 (the high moments) or §4 (the valuation supply) is used.
  The label should read "PROVED rel. BV (maximal endpoint), BT, Mertens, divisor bound, CRT; template RELAY (5)" rather than "rel. RELAY §§2–4".
* **F3 (§3, last paragraph).** Markov with threshold `U³V` gives only a constant fraction of exceptions. Write `U³Vψ(U)` for any `ψ→∞` (that is, `U^{3+o(1)}`).
* **F4 (§3 first paragraph, and the §1 upper bound).** Say that the upper bounds keep **pairwise coprimality of g,d,s** (and g squarefree), and drop only
  the roughness conditions. Without coprimality, an integer input with `q|(n,d,s)` frees the g-class at q, and (2) and (3) would fail to be uniform over
  nonunit digits. That uniformity is needed for the interval transfer.
* **F5 (§0 Triage, novelty).** Note that the bare count is already implied: by RELAY §4 supply (`F₂>U^α`), every prime `l≤U^α` occurs as a
  `(1,1,0)` column of some Type II solution. By SCARCITY §2, each least denominator has `O(log V)` prime factors. Together these give `≥U^{α−o(1)}` distinct
  Type II solutions. PACK's increment is squarefree, Y-rough, pairwise disjoint supports. Triage: RECORD-minor. **STATUS:** append at most
  one clause to the RELAY §1D row; do not add a new row. Literature priority for "almost all p have `≥(log p)^{3−o(1)}` solutions" is unchecked
  (Elsholtz–Tao prove averages); the "No priority claim" wording is adequate.
* **F6 (§2, optional clarity).** Add one sentence: for each of the four terms, use the upper Bonferroni bracket when the coefficient is positive and the lower one when it is negative.
  The gap is then `E_CRT` of a short-period function, which transfers like the rest.

## 4. Not checked
* The BV, BT and ET Thm 1.1 statements themselves (taken as cited). The Type II convention `p|y,z`, `p∤x` matches ET.
* RELAY §§3, 5–7 and the CHARGE dependency (not used by PACK).
* `PIVOTS.md` and later main commits, including `a2adea26c`.
* Literature priority.
* No large or numeric test of the analytic asymptotics; the replays are algebraic toys only.
