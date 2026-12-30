# Hostile cross-lab review: z133 RECIP at `911640503` (Opus)

Target: `notes/z133/RECIP.md` at `911640503` (the only file in `64dabdfcc..911640503`; no scripts or data were added).
Reviewer: Claude Opus (side agent z133-rrecip), independent of the Astra author.

**Verdict: ACCEPT-WITH-FIXES.** No CLAIMED proof, no major flaw. §2 (the list theorem) checks line by line. §3 is
correctly called "not proved" in the body, but the §0 Label line calls it PROVED. That has to change. **Triage: NULL**
(agree). STATUS delta: none (agree).

## 1. Coverage

Checked line by line:
* §0: Result, Label, Scope, Screens.
* §1: the size relations and the lift identity. I checked the lift algebra myself and checked the CHARGE §3 (2) exponents
  against `notes/z129/CHARGE.md` at `911640503`.
* §2: the CRT phase (4), the moment expansion (5), the diagonal and nondiagonal counts (6), the dyadic maximal step,
  Markov and the union over parameters giving (2), Erdős–Turán with the mesh giving (3), and every exponent of T, Y, k.
* §3: the error accounting of (7), the comparison of errors and main terms, and the crowd multiplicity.

Checked at the interface level only:
* SMOOTH §§1–2, §7 and QUADRATIC §1: notation, scales (5), the multiplier dyad `S=L^{λ+o(1)}`, and `Λ(W)`.
* SMOOTH §4 forward supply. It is not used, and the note says so.

Not checked:
* Whether (7) under (RL) actually feeds QUADRATIC (A) on the modified family. The note does not claim this.
* The meaning of the cryptic F1–F4 screen phrases against FRONTIER §4.
* The literature, and priority.
* Any asymptotic verification.

## 2. Replays

Scratch directory: `mktemp -d`, 1 GB `ulimit -v`, one process, under 45 s, run with `uv`.
* **CRT phase identity (4).** 2000 random cases of `(q,A,m,z,y,r,h)`. The exact `Fraction` equality
  `h c₀/(qAm) ≡ hz·inv(Am)_q/q + hy·inv(qm)_A/A + hr·inv(qA)_m/m (mod 1)` held in all of them, including `A=1`.
* **Moment counts (5)–(6), toy case.** I used `M=30`, `Q=5000` and `k=⌈log Q/log M⌉=3`. That gives 7 primes m in
  (30,60] and 560 primes q in (5000,10000].
  * The tuples whose rational reciprocal sums vanish (1645) are exactly the tuples with equal multisets (1645), and
    `1645 ≤ k!·7³=2058`.
  * The sum over q of the solutions of (5) mod q is 924878. Of these, 921200 are diagonal, i.e. #q × 1645. The
    remaining 3678 off-diagonal solutions are `0.031·n^{2k}`. The worst-case bound on the number of dyad primes dividing
    a numerator is `⌊log(2k(2M)^{2k})/log Q⌋=3`.
  * This is consistent with (6), and the O(1) constant is comfortably met.

These are toy checks of identities and counting structure only. They are not evidence about (RL).

## 3. Line-by-line findings

### §1
* **Scale ordering.** `T=exp(L e^{−.9w^.98}) < Y=exp(L e^{−.8w^.98})`, and medium primes are at most
  `exp(L e^{−w^.98})` by SMOOTH §2. So m lies above every medium prime and above `A,K ≤ T`, and `(m,A)=1` automatically.
  `P ≤ exp(2wL e^{−w^.98}) ≤ T` by SMOOTH (5). ✓
* **Lift.** With `4a−1=mPq` dividing `F_g(c)`, `g|a` and `(g,4a−1)=1`:
  * `4gu²=4a(a/g)c² ≡ (a/g)c²` modulo `4a−1`, and `4g(p+(a/g)c²) ≡ F_g(c)`. So k is integral.
  * `p+k=4a(p+(a/g)c²)/(4a−1)=4aV`.
  * `(V,c)=1`, since a common prime would divide p.
  * `k ≡ −p ≡ 3 (mod 4)` for hard `p≡1 (4)`.

  CHARGE §3 (2): `x/k≍a=p^{.05+o(1)}` (since `S=p^{o(1)}`), `gU²≤p^{.2+o(1)}` and `c≤p^{.05+o(1)}`. So the left sides are
  `≤p^{.7+o(1)}`. ✓ (Inherited from SMOOTH §7: the CHARGE debt is `U/(U,x/g)`. Its identification with c is SMOOTH's,
  not re-audited here.)
* **`2X≤qAM`.** `qAM ≥ qPM·E ≫_r XS`, and `S=L^{λ+o(1)}→∞`. ✓
* **Range of Q.** `Q≍XS/(PM) ≥ X/(T Y²)=p^{.05−o(1)}`, so `q>T^{260}, A, 2M` holds eventually. ✓ The note does not
  state this lower bound explicitly; see fix F4.

### §2, the list theorem
I find no error.
* **(4)** is the standard CRT fraction identity (replayed). z enters only through `e_q(hz·overline{Am})`. The
  coefficients b depend on q (mask, `overline q` mod A and m) but not on z, and `|b|≤2`. ✓
* **(5).** `q∤hA`, so the z-orthogonality gives exactly (5). If the rational sum vanishes: let ℓ have multiplicity α on
  the left and β on the right. Multiplying by ℓ·∏(other distinct primes) and reducing mod ℓ gives `ℓ | α−β`, and
  `|α−β|≤k<ℓ`. So the multisets agree. ✓
* **Nondiagonal tuples.** The numerator is nonzero and at most `2k(2M)^{2k}`. Since `k log M<log Q+log M` and
  `M≤Y²=Q^{o(1)}`, at most `2+o(1)` dyad primes divide it. Summing over q gives (6). Uniformity in q-dependent b holds,
  because only `|b|` enters after the triangle inequality. ✓
* **Maximal version.** Pad, split into binary blocks, apply Hölder with `(#blocks)^{2k−1}`, use disjointness of blocks
  at each level and superadditivity of `x↦x^k`. This gives `(C log 2M)^{2k}`. ✓
* **Markov.** `#bad(q,z) ≤ Q·16^k(k!+1)·T^{520k}(C log 2M)^{2k}` per parameter, using `M^k≥Q`. The union is over
  `h≤T^{260}` and `∑_{A≤T}A, ∑_{K≤T}K≤T²` each, so `T^{264}≤T^{265}`, plus `O(L)` dyads.
  * `k log T ≤ (.05e^{.8w^.98}+1)·L e^{−.9w^.98} = O(L e^{−.1w^.98})`.
  * `k log k` and `k·w` are much smaller.
  * So (2) holds, with average list size `Q^{o(1)}`. The `Q^{1−ε/2}` corollary follows. ✓
* **(3).** δ_m is monotone, so rounding to the `1/⌈T^115⌉` grid gives `O(T^115)` m-subintervals. On each one,
  Erdős–Turán gives `N_J/H + Σ_{h≤H} h^{−1}·2·M T^{−260}`. In total that is `O(M T^{−260}) + O(T^{115}·M T^{−260} log T)`,
  plus a mesh error of `O(M T^{−115})`. The result fits `O(M T^{−110})`. Negative h is handled by conjugation. ✓
* The lists do not depend on p mod q. ✓ (Important for scope; stated correctly.)

### §3
* **Bad q.** At most `T·2·QT^{−120}·O(M)`, because `δ_m<1` gives at most one c per class mod qAm. ✓
* **Good q.** `2T·Q·O(MT^{−110})`. ✓ The total `O(QMT^{−100}) ≍ XS T^{−100}/P ≤ XT^{−98}` uses `S≤T²`, which holds
  since `S<L` (SMOOTH (3)). That fact is unstated; see fix F4.
* **Errors against main terms.** `Λ(W)≥T^{−1}` and `E,φ(K)≤T`, so the main term is
  `≥ e^{−w^.99}XT^{−3}/(L log M) ≫ XT^{−98}`. ✓
* The `Λ(U)` ratio of the main terms is trivially exact for `(P,U)=1`. ✓
* **Crowd.** At most `L/log Y = e^{.8w^.98}` choices of m, and at most `≤22` dyad q dividing `F_g(c)≤p^{1.1+o(1)}`. ✓

### Positional claims
I searched for any claim that actual roots avoid the lists, or for any use of root positions. There is none. "Avoidance
by the actual roots is open" (§0), "No bound proved on the number of q with the actual translating root on the list"
(Scope), and "(RL)… **not proved**" (§3) are all present and accurate. ✓

## 4. Challenges (substance)

**C1. How strong (RL) is.** (RL) is essentially as hard as the estimate it replaces, and the note should say so.
* *Necessity.* By the bad-q accounting above, a failure of the pooled estimate (7) at relative scale `T^{−O(1)}`
  already forces `≥QT^{−O(1)}` primes q with an actual root on its list. So (RL) is necessary at that scale, not only
  sufficient.
* *Sufficiency.* (RL) follows from a q-averaged large-value or L² bound at the actual roots, of the form
  `Σ_q |Σ_{m∈I} b_{qm} e_q(h z_q·overline{Am})|² ≪ Q M² T^{−1000}` uniformly in the parameters. This is a DFI-type
  bilinear sum over roots of quadratic congruences, with q-dependent weights, at discriminant `4pg=Q^{20+o(1)}`.
* This is exactly the root-position barrier of SMOOTH §8 ("Scale barrier", "incomplete quadratic-root phases"). It is
  now paired with an extra m-average.
* So RECIP *re-encodes* QUADRATIC's "one extra medium prime" obstruction. It does not reduce it. This is consistent with
  NULL, but a reader of the Result line could think the difficulty had shrunk.

**C2. The reciprocal moment is not used by any deduction.** Already k=1 (Parseval) gives a list bound for **every** q,
with no exceptional q:
* `Σ_z|S_q(z)|² = q Σ_m|b_{qm}|² ≤ 8qM`, because `overline{m₁}≡overline{m₂} (q)` forces `m₁=m₂` when `m<q`.
* So `|𝔈_q| ≤ q·T^{O(1)}/M = q·Y^{−1+o(1)}`.

Both this list size and the `Q^{o(1)}` lists leave (RL) equally open. Heuristically both meet (RL)'s threshold
`QT^{−120}` easily, since `Y≫T^{1000}`. The 2k-th moment only improves an *average* over q. That gain would matter for a
varying-p, large-sieve corollary, which is out of scope and, for almost all p, not news about ES. Present the
reciprocal moment as an optional sharpening, not as the engine.

**C3. Is (RL) believable?** The lists are independent of p mod q, so a random residue meets a list with probability
`≈2|𝔈_q|/q`, and the expected number of bad q is `Q^{o(1)}`. That expectation is far below the threshold. But p is
fixed and adversarial: the lists depend on p mod m, while the roots depend on p mod q. No mechanism decorrelates them
at a single p. **Falsifier:** any construction of p in which the roots mod q of `−4pg` correlate with the m-reciprocal
phases (for example through a reciprocity law linking `p mod q` and `p mod m` along `mPq≡−1`) would refute (RL) at that
p. The note does not assert any such law, which is correct.

## 5. Required fixes

* **F1 (§0, Label; required).** Replace "PROVED (list size and transfer §§1–3, …)" with "PROVED (§2 list theorem;
  §1 lift rel. SMOOTH §7 / CHARGE §3); §3 transfer (7) CONDITIONAL on (RL), which is open". As written, the Label
  contradicts §3's own "not proved".
* **F2 (§0 Result or Scope, then §3 after (RL); required).** Add one sentence:
  * (RL) is necessary up to `T^{O(1)}` for the pooled estimate.
  * It would follow from a q-averaged bilinear bound on quadratic-root phases at discriminant `Q^{20+o(1)}`.
  * That is the SMOOTH §8 root-position barrier.

  This makes clear that the obstruction has been re-encoded, not reduced (C1).
* **F3 (§2, after (2); recommended).** State the Parseval baseline `|𝔈_q|≤qY^{−1+o(1)}` for every q, and that the
  2k-th moment improves only the q-average (C2).
* **F4 (§1, §3; minor).** Make the following explicit:
  * the lower bound `Q≥X/(TY²)` that gives `q>T^{260},A,2M`;
  * the bound `S<L≤T` used for `XT^{−98}`;
  * that T here equals SMOOTH's Z. "The lower cutoff X/T of SMOOTH (Q)" should read X/Z there. Note also that T also
    denotes 1 or p in the SMOOTH §7 / CHARGE lift.
* **F5 (§0 Screens; minor).** "The root mod q is retained also near squares" and the F1 phrase "fails at odd unit
  squares" are unreadable without context. Rephrase them, or point to the exact FRONTIER §4 line.
* **F6 (§0 Review).** Update the Review line to cite this review.

## 6. Triage

NULL, as proposed: a sparse-list reformulation of an open positional estimate. It moves no STATUS item. At most, it is
a clause in the existing FRONTIER line on the SMOOTH/QUADRATIC root-position barrier (merge by root cause), and it is
not a new TARGET. No positional claim is made, and none is needed for what is labelled PROVED, once F1 is applied.
