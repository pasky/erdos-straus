# Hostile cross-lab review: z133 BYPASS §§6–8 at `aab78687d` (Opus, reviewer C)

Object: `git show aab78687d:notes/z133/BYPASS.md`. The diff `6b0d72e65..aab78687d` touches only this note: new §0 Result/Label/Triage/STATUS-delta lines for §§6–8, plus new §§6–8. It adds no scripts or data.
Author lab: GPT (Astra). Reviewer: Claude Opus, independent, hostile.

**Verdict: ACCEPT-WITH-FIXES.** No CLAIMED proof of ES, and no major flaw found. The new mathematics is the per-event log-period minorant (§6). It is sound as written, and so are the §§7–8 arithmetic and budget. The required fixes concern wording, labels and the STATUS delta, plus one load-split sentence in §8.

**Triage: RECORD, repository-internal joint prescription.** This is the same class as z111 STEER. Neither exponent (1/4, 1/3) improves individually. The §6 lemma is a reusable method tool and merits a FRONTIER mention.

## 1. What I checked, line by line

### §6 Lemma (multiscale minorant): correct
* **Local lemma.** With `x_E=β^{s_E}Pr(E)`, `ρ=(3/4)logβ`, incident weight ≤ρ per prime and `x≤1/4`, we have `∏_{F∼E}(1−x_F) ≥ exp(−(4/3)ρ s_E) = β^{−s_E}`. So `Pr(E) ≤ x_E∏(1−x_F)` holds with equality, and the asymmetric LLL gives the conditional bound `≤x_E`. Deleting weight S multiplies avoidance by at most `∏(1−x)^{-1} ≤ e^{4S/3}`. Verified.
* **Energy (7).** I checked the import chain against the sources:
  * `POINTWISE_OMEGA11.md` Lemma 1.1 reduces the energy to `G′ ≤ 𝔼_z Q_{μ′}(Ĥ(z))`.
  * Its first-free-digit increment `λ^{i0+1}−1`, and the edge bound `λ^{i0+1}λ^{2(v−i0−1)} ≤ λ^{2v}`, match the note.
  * `POINTWISE_OMEGA10.md` Thm 3.4 (line 310) indeed states `Q_μ(𝓗) ≤ ∏_{E∈𝓜}(w_E−1)` for **every** matching, provided all edges have `w_E≤2`. It is pointwise in z, so a matching chosen after seeing z is legitimate.
  * With `λ_q=2^{log q/(2l)}` and events ordered by nondecreasing `l_E`, every earlier edge has `w_E ≤ 2^{l_E/l} ≤ 2`.
  * By convexity, `2^x−1 ≤ x` on [0,1], hence `w_E−1 ≤ l_E/l`. Verified.
* **Matching sum.** Take 𝒟(z) to be a maximal prime-disjoint matching of true earlier events that avoid A's free primes. The event {𝒟(z)=𝒟} implies two things: every E∈𝒟 holds, and every earlier event disjoint from 𝒟∪A fails. These are independent of each other and of A. The exterior avoidance is at most δ·exp((4/3)·deleted weight). The deleted weight consists of three parts:
  * later events, costing `≤W/l` because `l_E ≥ l`;
  * A's neighbours, costing `β^{s_A}`;
  * the neighbours of each E∈𝒟, costing `β^{s_E}`.

  Multiplying by `Pr(E)` turns each `β^{s_E}` into `x_E`. Summing over 𝒟 gives at most `∏(1+x_E l_E/l) ≤ e^{W/l}`. So (7) holds with C=7/3. Verified.
* **Truncation.** `τ=C′(W+L log(2N+2))` with `l≤L` gives `2^{−τ/(2l)}e^{CW/l}x_A ≤ .01/(N+1)^3`. Verified.
* **Ordered-square minorant.** `B=1−∑I_i(1−∑_{j<i}I_ju_j)²` satisfies `B≤F` pointwise. The error is `F−B=∑_{i>i₀}I_i(∑_{j<i}I_j(G_j−u_j))²`, so Cauchy gives `𝔼(F−B) ≤ N²∑_j Pr(I_j)·err_j ≤ .01δ`. Then `𝔼|B| ≤ 1.01δ ≤ 1.03·.99δ`. The level is `3L+2τ`. Verified. The construction is identical to z79 §9.2 and H4 Lemma 5 except for the per-event weight.

### §7 arithmetic: correct
* **II2 at f.** With `a=2, c=3, d=(f+1)/24` we get `4acd−1=f`, and `−4a²d=−16d≡−2/3 (mod f)` because `24d≡1`.
  * `B=(pc+a)/f` is an integer, and `4aBcd=(f+1)B=pc+a+B`.
  * This gives `1/(aBd)+1/(pacd)+1/(pBcd)=4/p`. Verified.
  * It matches the z78 §6 II2 row, period `m=f`.
* **HJ at g.** `p/g=[v,t,u]` with `u=2`, `t=(g+1)/2`, `v=(p+2)/g`.
  * `tu−1=g` and `vg−2=p`.
  * `(g/p)=(p/g)=(−2/g)=−1` for `g≡7 (8)`.
  * All digits are ≥2, so `A_min≤g`, and `J≤A_min`. Verified.
* **D/P lists.** These are FREE §1's lists with separate cutoffs. The `V=1`, `U=1` and interior-record cases reproduce D (n<g) and P (x,y<g). The sign filter is equivalent to `χ(a)=χ(UV)` via reciprocity at `p≡1 (8)`, and it removes unit squares. No tested modulus is divisible by g: n<g in D; in P, g is prime and x,y<g. Verified.
* **f-multiples compatible with (9).**
  * In D: `u≡2/3`, with least representative `(2f+2)/3`, which is an integer since `f≡2 (3)`. Also `(n+1)/u≡3/2`, with least representative `(f+3)/2`.
  * In P: one variable is `≡0 (mod f)`, the other `≡2/3 (mod f)`.
  * The resulting mass `≪M²/f²` is correct. The conditional weight is `1/φ(n/f)`, with `n/f ≳ f/6`, so no f-multiple atom is individually heavy.
  * Example check: the P-atom `x=f, y=(2f+2)/3` is live, with conditional probability ≈`3/(2f)`. It is avoided, not forced.
* **"13/3" comparison.** The single-width budget `2M·(L³+M²)` at `M=L^{4/3}` is `L^{13/3}`, against `L⁴+M³≍L⁴`. Verified. The improvement is real: single width would force `λ′+3κ′≤1`, so κ near 1/4 and λ near 1/3 could not hold together.

### §8 transfer and budget: correct modulo fix M1
* **Safe law (BLIND §§2–3) for the union of ET, D and P, as infinite menus.**
  * BLIND §2 needs no unit square in any atom. ET has none by Prop 1.6, and D/P have none by the sign filter.
  * It also needs polylog truncated moments `∑N^j/m`. D has `N≤τ(n+1)`, P has `N≤τ(n)`, and ET is covered by BLIND §2.
  * Allowed measure is `≥1−2/8`. Intersecting with a sign half leaves `≥1/4`, so the density is ≤4 per prime and (11) holds with 8 to spare.
* **Envelopes, (12) and (13).** These mirror STEER §3 with `R_q=8`.
  * The Hölder interpolation gives `t^{d+O(a)}`.
  * The Y-smooth costs `(log Y)^{O(1)}=(log M)^{O(1)}` are `L^{o(1)}` because `M≤L²`. This is the role of the range condition.
  * `Y=M^K>R`, and `Y<f` eventually.
  * For f-multiples, Hölder with a=1/4 gives `f·M^{O(1)}f^{−3/2}`. Verified.
* **Budget.**
  * `W ≤ ∑Z′_E l_E ≪ L·L^{3+σ}+2M·M^{2+σ}`.
  * `L_max log N ≪ M·M`.
  * `log Q ≪ R+log M·(L^{3+σ}+M^{2+σ})`.
  * Hence `log Z≍R`. Verified.
* **Prime selection.**
  * Event moduli are `<g²=e^{2M}<e^R<r₀`, and `log lcm ≪ g²+log Z ≪ Z`.
  * The coefficient supremum is trivially `|𝔼Bχ̄| ≤ 𝔼|B|`.
  * Real characters with conductor dividing `Q′` give ±1. Otherwise some free odd first digit q exists: the f and g first digits are pinned, and `8|Q′`. The relative coefficient is then `<1/4`, using load(q)≤ρ.
  * The subsequence uses STEER §4's log-free density route: choose `L∼(c₀logU)^{1/(4+η)}` and `M∼(c₀logU)^{1/(3+η)}`. This gives `M≍L^{(4+η)/(3+η)}∈(L,L²]`, and κ,λ follow. Verified at interface level.

### Independent replay (EVIDENCE, finite illustration of §7)
I wrote my own brute force rather than reusing the note's shortcut (scratch: `mktemp -d`, uv, `ulimit -v 1000000`, `timeout 45`, run time under 5 s). It does not use the "unit square" argument for even periods. It enumerates all seven z78 §6 rows directly for periods m<23. J(p) is computed directly over coprime U,V≤31 with ceiling-HJ length.

For `p=5806081, f=23, g=31` it finds:
* p prime, `p≡1 (840)`, `3p+2≡0 (23)`, `p+2≡0 (31)`;
* **no ET hit with period <23**, and the II2 hit at 23;
* **J(p)=31**, attained by `(U,V)=(1,31),(2,31),(31,1),(31,2)`;
* **A_min(p)=31**, with word `[187293,16,2]`.

All of this matches the note.

## 2. Required fixes (by location)
* **M1 (§8, "Take K>C₀+10 … all loads above Y bounded by ρ").** The f-part is ≤ρ/2. The f-free loads at q>Y are only said to be "≤ρ", so the total load at such a q could reach 1.5ρ. That would break §6's hypothesis and the (G) free-prime saving. Either require f-free late loads ≤ρ/2 (Markov costs the same, since `M^{C₀}/Y=o(ρ²)`), or state the bound for the total load. It is a one-line fix.
* **F1 (§0 STATUS delta).**
  * Insert "for **infinitely many** primes `p≡1 (840)`". The current "Simultaneously at primes … one can force" lacks the quantifier.
  * Say both minima are finite (`H_ES=f`, `J=A_min=g`).
  * Merge the text into the existing §1D seven-chart row as a clause, not as a new line. The row is already 5 lines and the cap is 6 per item.
  * Keep "no (G)" for the sequence and "(G)" for prescribed pairs, as drafted.
* **F2 (§0 Label for §6–§8).** The phrase "internal finite energy and local lemma inputs" should name the actual inputs:
  * `POINTWISE_OMEGA11.md` Lemma 1.1 (filtration);
  * `POINTWISE_OMEGA10.md` Thm 3.4 (matching form);
  * `H4_NOT_POLYLOG.md` Lemma 5 and Lemma 7b/§5 (G);
  * BLIND §§2–3 (safe law);
  * the z78 §6.2 mass bounds;
  * the z79 §§8–9.3 transfer interfaces.

  §§7–8 already lean on these.
* **F3 (§0 Result §§6–8).**
  * "At the **same** primes" is ambiguous, because §§1–5 discuss other primes. Write "at a single prime p".
  * State the range: `f≡−1 (24)`, `g≡7 (8)`, `L<M≤L²`.
  * State that exact (f,g) pairs need (G). Without (G) the result is only an unbounded sequence with `M≍L^{(4+η)/(3+η)}`.
  * The claim "answers the z79 §8 two-size question in this range" should carry the same (G) qualifier.
* **F4 (§7 finite illustration, form).** Add a replay script under `scripts/` with an exact command line, per AGENTS §6. At present the replay is prose only. My independent replay confirms the numbers.
* **F5 (§0 Review).** Update from "none" to point to this file and any sibling reviews.

Optional:
* In §6, state C=7/3 explicitly.
* Say "unconditional" means on the base fibre.
* Note that ties in `l_E` are harmless.

## 3. Scope, labels, falsifiers
* **Labels.** "PROVED rel." for §§6–8 is appropriate with F2. "EVIDENCE" for the finite illustration is correct.
* **Scope.** The note does not overclaim:
  * the primes are chosen soluble primes, not a hit criterion;
  * no individual exponent improves;
  * FREE's every-fixed-least-nonresidue (q≥11) clause is explicitly **not** asserted jointly, since here squares run through an absolute b;
  * the novelty search is internal only. My `git grep` found no earlier joint H_ES/J statement; z79 §8's "Next target" is indeed the posed question.
* **Falsifier screens.** These are satisfied:
  * F1: atoms avoid unit squares.
  * F2: numerator 4 only, with no 131/241 transfer.
  * F3: no composite inputs.
  * F4: selected primes with explicit witnesses at f and g.

## 4. Not checked
* §§1–5 of BYPASS, which come from the earlier commit `6b0d72e65` and lie outside this diff.
* The proof of OMEGA10 Thm 3.4 itself: I checked its statement and the hypotheses used. The ET mass and moment estimates of z78 §6.2/BLIND §2 were not re-derived.
* The analytic inputs: clean scales, the log-free density (7), (G0)/(G1), Page–Landau. They are used as in STEER and z79 §9.3, checked only at interface level.
* The precise constants in (11) and BLIND's potential.
* No asymptotic computation was attempted.
