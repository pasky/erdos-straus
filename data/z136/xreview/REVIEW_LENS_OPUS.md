# Hostile cross-lab review — z136 LENS (`notes/z136/LENS.md` at `9718ff758`)

Reviewer: Claude Opus (side agent z136-rlens). Author lab: GPT Astra. Read via `git show 9718ff758:notes/z136/LENS.md`.
`git diff fe0055107..9718ff758` touches only the note (243 lines). There are no lane scripts or data, so there is nothing
computational to replay beyond the constants.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §§0–4 and §8. The coverage lemma (§2), the pin transfer
(§3), the label supply (§4) and every exponent identity check out by hand. The required fixes are about form and scope:
notation collisions, uniformity and onset quantifiers, one sloppy "soluble population" sentence, the labelling of §8, and
how the STEEP dependency is labelled. I spot-checked the upper half of (3) and B.2 (§§5–7) at the level of geometry, case
table, Hölder and numerics only (see "Not checked"). **No CLAIMED proof or disproof of ES**, and none is asserted.

Triage: I agree with **BARRIER-SCOPED**, STATUS delta none. Theorem A is in substance also a METHOD-CX against
congruence-pin constructions of a counterexample to the pair method. If FRONTIER §6 has an existing pin/least-nonresidue
line, merge it into that.

## 1. Coverage (what was checked)

| item | check | result |
|---|---|---|
| §1 exit identities | X: `1/N+R/(pN)=4/p`; Y: `1/(pN)+R/N=4/p`; `R/Z=1/a+1/b` with `a=(u+v)Z/(uR)`, `b=(u+v)Z/(vR)`, integral iff `R∣u+v` for coprime `u,v∣Z`, `(R,Z)=1` | ✓ by hand |
| pair → ratio | `r≡±s`, cyclic `(ℤ/R)^×` for odd prime powers; `B(r/s)∣B(r)B(s)`, `B(rs/M)∣B(r)B(s)B(M)`; `u/v=1` impossible as `R∤2` | ✓ |
| link → `−ℓ` square | X: `R≡−p (ℓ)`; Y: `R≡−1/p (ℓ)`; so `(−R/ℓ)=(p/ℓ)=−1`. With base prime `q≡3 (4)` and R an odd power, reciprocity gives `(ℓ/R)=(−q/ℓ)=−1` and hence `(−ℓ/R)=1` | ✓ |
| privacy of large primes | same face: `q∣R−S`; across faces: `q∣RS−1`; both `<exp(w²)` | ✓ |
| §2 character table | brute force over all pairs on cyclic G of orders 22, 30, 46: the values are exactly 1/5 (generic), 7/25, 9/25, 11/25 (O(g) pairs), 13/25, 17/25 (O(1) pairs); the maximum with an order >2 character is 11/25 | ✓ replayed |
| (6) exponents | `g(11/25)^n` decays iff `x log(25/11)>a`; at `x=2a/log5` the ratio is 1.0202 >1 (equivalently `11/25<1/√5`) | ✓ |
| §2 Markov/TV/translation/deletion | missed uniform mass ≤ deleted (binomial tail, deterministic in the draws) + TV ≤ √(Parseval) by Cauchy; J translation pairs give independent uniform shifts; union over `≤(ex/c)^{cw}` deletion patterns against a fixed `L^{−d₀}` | ✓ (d₀≤d″, so c must be small: stated) |
| small sanity sim | R=31, five-colour words: full `G²` coverage for 92% / 99% of random draw lists at n=8 / 10 | consistent |
| §3 mark model | `P(q∥N)=(q−1)/(q(q−1))=1/q` on units mod q²; exclusive across labels; exact-set probability `∏(1−1/q)∏_{S}1/(q−1)` gives weighted distinct draws; `λ=τw−2log w+O(1)`; (7) = `L^{−D_τ(x)+o(1)}` | ✓ |
| §3 comparison inequality | exclusive vs independent at one q: `∏a_i(1+Σu_i)` vs `∏a_i∏(1+u_i)`, `u_i≥−p_i≥−1` in the decreasing case | ✓ |
| §3 Bonferroni | via thinning `T'~Bin(T,v)`: even truncation is an upper bound, with error ≤ `E C(T',h+1)=v^{h+1}E C(T,h+1)≤(vμ)^{h+1}/(h+1)!`; at `h+1≈10L^{β′}` this is `≈exp(−13L^{β′})` | ✓ |
| §3 Möbius truncation | `C(s,i)≤C(s,m)C(m,i)` for `i<m≤s`; majorant `(1+3^m)C(|S|,m)`, model mean `≤(3eτ/C)^m`; term/class counts `exp(O(wh+mL^τ))=P^{o(1)}` because `τ+β′<1`; GRH error per class relative `P^{−η+o(1)}`, ≪ `exp(−3L^{β′})` | ✓ |
| §3 Markov tail | `P(T<μ/4)≤2e^{−L^{β′}}/(1−v)^{μ/4}≈2e^{−3L^{β′}/4}` | ✓ |
| §4 A numerics | `h=4/log5=2.48534`, `1−h/e=0.08569>.085`, `1−D₁(h)=0.22266>.222`; the identity `1−D_{1−β}(h)−β=h(1−log(h/(1−β)))` was checked numerically at β=.01,.05,.08 | ✓ replayed |
| §4 A label count | `√Q log²Q≈Lw⁶` vs `Q/(ℓw)≈10⁵Lw⁷`, which explains `w⁸`; `a=2` is optimal under pointwise GRH (`f(a)=a−1−D₁(2a/log5)` peaks at a=α<2) | ✓ |
| §4 B | `α−1−D₁(√5)=√5−2` exactly (`√5 log√5=α`), 0.236068; optimum at `x=√5`; mean-square exceptions `ℓ²log⁶Q/Q=L^{0.2+o(1)}=o(ℓ)`; W ≤ P^{.00003}; the population is equidistributed over the nonsquare classes at ℓ by GRH mod W | ✓ |
| §6 weights (spot) | `Σ_{q≤ℓ}1/q≈log w` (so `L^{o(1)}`, not `L^{O(1)}`); `c_H=.1+.9λ` from `log log Y=.1w`; `8·.109=.872≤.88`; H≥P^{1/15} gives `P^{.06}`; Shiu `R≤V^{.3}` for `V≥L^{16}/2`, `R≤L³` | ✓ |
| §7 geometry and table (spot) | pure points on lines/planes in ℚ² and ℚ³ (≤3 on a line, three force an axis; in 3D two force a coordinate plane; four on a plane force a coordinate plane through 0 by pigeonhole on opposite pairs); every row has `u(k+E)=1` and `C≥C₀`; `7.88^{1/3}=1.98995`, `3.88^{1/2}=1.96977`; loss `8δlog100+.003=.006684<.0067`; net exponent ≤ −.0033 | ✓ replayed |
| §7 pairs | k=2: `C=5,u=½` gives `L^{√5−2}` exactly, matching the lower bound; the other cases give ≤ `L^{0}`; Hölder `θ^u v^{1−u}=1` with `v=C^u≤3` | ✓ |
| B.2 corollaries | third root: `t=r₃, j=2, V=M`, negative sign; r itself: `t=r, j=2`, which forces `ν_q(B(r))>0` on the overdrawn q; ratio −1: `j=1,V=1`; divisor injectivity: `B(d₁/d₂)∣lcm(d₁,d₂)∣Z/(B(r)B(s))`, contradicting (5) | ✓ logic |

A plausibility cross-check of B.2: at the pair saddle about one fifth of the roughly √5·w used primes sit in the unused
column. That gives about `2^{.45w}=L^{0.31}` free divisors against `R≈L^{1.8}` classes, so injectivity up to sign is
birthday-consistent. No tension.

## 2. Required fixes (by location)

1. **Notation collisions (§§1,3,5,6).** `h` means 4/log 5 (§1/§4), the Bonferroni order (§3), and the number of long mixed
   slots (§5–7). `λ` means the Mertens mass (§3) and the weight .01 (§6). `Y` means a face and `exp(L^.1)`; `τ` means a
   band exponent, with `τ₀` the divisor function; `d` serves as d, d′, d″, d₀ and also `a−1−D`; `C` is reused freely. In
   §4 ("x>h (h from §1)") and §3 ("h=2⌈5L^β′⌉") this invites misreading. Rename, e.g. `h₀=4/log5`, `H_B` for the
   Bonferroni order, `Λ` for the Mertens mass, `Y₀=exp(L^.1)`.
2. **Theorem A quantifiers (§1).** State "for P≥P₀(η,β,ε), uniformly in W, a₀ and ℓ". The proof gives this, since all GRH
   errors are uniform for `W≤P^{1/2−η}`, but the statement omits it. Also say explicitly that linkage is determined by the
   pin, because `ℓ∣W` fixes `R mod ℓ`.
3. **"in particular this is a population of soluble primes" (Thm B.1).** This is false as worded. The correct statement:
   a proportion `1−o(1)` of it is soluble, by the pair itself (§1 exit). The rest of the population is not shown soluble.
4. **§8 label.** §8 is interpretation ("cannot be iterated down to a singleton", "cannot certify such a miss"). Mark it
   **Assessment**, or say it is outside the §0 PROVED label. "Cannot be iterated" should read "the theorem gives no
   conclusion for progressions with `W>P^{1/2−η}` or for single primes". It is not a proof that refinement fails.
5. **§0 Label, STEEP dependency.** B's upper half and B.2 use STEEP §1's window and its tail (`L^1.03<R<L^2.7`) and the
   STEEP §3 sieve machinery. STEEP's review is ACCEPT-WITH-FIXES with fixes "not separately reviewed", and it checked
   Shiu/Selberg only at hypothesis level. Write "rel. STEEP §§1–6 (internal; Opus ACCEPT-WITH-FIXES)" so that the
   inheritance is visible.
6. **§0 Result wording.** "≫log L distinct large primes" should say `≥10^{−4}log L` primes `q>exp(L^{.1})`, `q≠p`, to
   match (5). "stretched-exponentially small" means `exp(−(log P)^β)`; state it in that form, since it is not
   stretched-exponential in P.
7. **§2 constant dependence.** Say that `c` must satisfy `c log(e(x+1)/c)<d₀` with `d₀≤d″` fixed by (6). This is
   independent of J, so larger J does not help. The note's "deletion constant may be small" is right but terse.
8. **Minor.** §3 "(1+o(1))exp(−λ)λ^n/n!" holds for the exact λ; the later replacement by `τw` costs `L^{o(1)}`, so say so
   once. In the §5 parenthetical, "lower-case l, distinct from the prime ℓ" is a typographic hazard; use another letter.

None of these changes a theorem.

## 3. Stress points tried (no failure found)

* **Pin containing label primes or band primes.** `p mod R` never enters the coverage event, which depends only on the
  residues of the marked q. Band primes dividing W cost `Σ1/q≤L^{1−w}/w²`. ✓
* **Growing Bonferroni order against a Möbius truncation of a Boolean function with about exp(L^τ) variables.** It is
  controlled by `τ+β′<1`, and in A by `τ<1−β′`, `β′>β`. ✓
* **B lower bound below the pointwise GRH range** (`α<2`). It is handled by mean square over the classes mod 4ℓ plus
  equidistribution of the population mod ℓ. ✓
* **Short relations of size `L^{O(bj)}`.** Each base prime contributes at most one power per dyad, so there are O_b(j)
  labels. ✓
* **Upper-half sharpness.** The saddle `C=5,u=½` reproduces √5 exactly, so the five-colour count is genuinely tight at
  this level. ✓
* **F1 screen.** It is correct: an odd square has no ℓ with `(n²/ℓ)=−1`.

## 4. Not checked

* The derivation of (11) line by line: the Selberg sieve remainder at level `P^.01`, the Shiu hypotheses for the stated
  weights, and the successive removal of slots. I checked these only at order of magnitude, mirroring the reviewed STEEP
  §3.
* The rank count (9) via adjugates, beyond the cyclic-group root counts. The completeness of the slot/column bookkeeping
  in (8) for higher multiplicities `ν_q(Z)≥2` was checked in principle, not by enumeration.
* STEEP itself, VEER §6's lifts beyond the `R/Z` splitting identity, and the Lean-GRH provenance (campaign convention).
* No numerical census exists or was run, and the onset is ineffective, as the note says.

Scratch: `mktemp -d` → `/tmp/tmp.KdWYv8VrB4/c.py` (a character table, constants and a small coverage simulation; <1 s,
`ulimit -v 1000000`).
