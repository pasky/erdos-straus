# Hostile cross-lab review — PORCH §§4–5 and their §0 statements (z136)

Reviewer: Claude Opus (side agent z136-rporchc), on Astra's `notes/z136/PORCH.md` at `30034b5b3`
(the diff `fe0055107..30034b5b3` touches only that note within lane note, scripts and data; there are no new scripts or data).
Scope of the review: §0's "Further result (§§4–5)", the Label, Scope and Triage lines as they concern §§4–5, §4 and §5.
§§1–3 were reviewed elsewhere. I re-checked only the parts of §3 that §5 imports: the flexible seed and the canonical-label
pivot induction, adapted to the modulus 8.

**Verdict: ACCEPT-WITH-FIXES.** Both theorems are correct as stated. I found no mathematical gap. The fixes concern
framing, priority and comparison, the §0 wording, and three proof steps left implicit. Proposed triage: **BARRIER-SCOPED**,
as the note proposes. STATUS delta: none (agreed). I see no claimed proof of ES and no major flaw.

## 1. §4 (two globally signed, individually funded roots on Y): checked line by line

Setting: `p≡1 (4)`, `p≥5`, `R≡3 (4)`, `N=(pR+1)/4`, so `gcd(N,R)=1`. M, r and s are positive rationals with
`B(M)B(r)|N`, `B(M)B(s)|N`, `r²≡s²≡−M (R)`, `r≡±s (R)` globally, `r≠s` and `rs≠M`.

* **T/B(M) is an integer square.** Write `v(B(x))=|v(x)|`. Funding gives `|m|+|i|≤n` and `|m|+|j|≤n`. Then
  `|i−j|+|i+j−m| ≤ |i−j|+|i+j|+|m| = 2max(|i|,|j|)+|m| ≤ 2n−|m|`. The parity is `≡2i−m≡m`. Hence
  `v(T)−|m|` is even and nonnegative. ✔
* **The signs.** If `r≡s`, then `r/s≡1` and `rs/M≡r²/M≡−1`. If `r≡−s`, the residues swap. The two cases are
  exclusive because R is odd and greater than 1, and all letters are units since they divide N. A ratio is not 1 as a
  rational, by `r≠s` and by nonduality. ✔ (The note uses `gcd(N,R)=1` without stating it.)
* **The parametrisation.** A reduced `P/Q≡−1` with `P>Q` gives `P+Q=uR`, so it is `(uR−V)/V` with `u≥1` and `uR>2V`.
  A reduced ratio `≡+1`, `≠1`, is `(wR+Z)/Z` with `w≥1`. ✔
* **(2).** `16N²=16T·B(x)B(y)` gives `(pR+1)²=L(uR−V)(wR+Z)`. ✔
* **`La≤3p²`.** From `(pR+1)²>L(uR/2)(wR)` we get `La<2(p+1/R)²≤2(p+1/3)²<3p²` for `p≥5`. ✔
* **F.** Modulo R, (2) reads `1≡−LVZ`, so `F=(1+LVZ)/R∈ℤ_{>0}`. ✔
* **(3).** I expanded it myself:
  `p²R²+2pR+1 = LaR²+L(uZ−wV)R−LVZ`, which gives `FR = DR²+L(uZ−wV)R−2pR`, so `DR=2p+F+L(wV−uZ)`. ✔
  Substituting `LVZ=FR−1` and `L(wV−uZ)=DR−2p−F` into `DVZ−F(wV−uZ)` gives `(2pF+F²−D)/L`. ✔
* **The top range.**
  * `VZ≤3p²/(16Ta)` follows from `La≤3p²`.
  * The two summands of the hypothesis give `VZ/R<3/(64a)` and `VZ/R<3/(64p)`.
  * `F≤2LVZ/R≤2(3p²/a)(3/(64p))≤18p/64`. ✔
  * `|D|≤(2p+F)/R+L|wV−uZ|/R`. This uses `|wV−uZ|≤max(wV,uZ)≤uwVZ`, which the note does not state. Then
    `|D|≤p+9p/64<2p`. ✔
  * `|K|≤3pF/L+|D|/L≤6pVZ/R+3pVZ/R+aVZ/R≤27/64+3/64<1`, using `1/L≤VZ` and `F²<pF`. ✔
  * So `K=0`, hence `D=2pF+F²≥2p+1`, which contradicts `|D|<2p`. ∎ ✔

**The exact label bounds.**
* Every nondual globally signed pair has `R≤4p²/T+4p³/(Tuw)`.
* Since `T≥B(M)` and `uw≥1`, this gives `R≤4p²(p+1)/B(M)`, which is the precise form of §0's `R≪p³/B(M)`.
* The unconditional threshold is `R>4p²+4p³`: above it, every such pair is dual. This holds at every p and every
  reserve, with no hypothesis on (1).

**Replay (EVIDENCE; `/tmp/porch_opusc.rIfUbL/t4.py`, exact rationals).**
* Method: an exhaustive enumeration, at each R≡3 (4) in the range, of all (M,r) with `B(M)B(r)|N` (all signed
  valuation splits per prime), all same-M pairs with a global sign, and the asserts T∈ℤ, T/B(M)=□ and the displayed
  bound with the actual (u,w).
* Ranges and results:

  | p | R range | nondual pairs | max R of a nondual pair | max R/bound |
  |---|---|---|---|---|
  | 5 | <3000 | 4 | 3 | 0.010 |
  | 13 | <3000 | 20 | 11 | 0.009 |
  | 17 | <2500 | 14 | 247 | 0.036 |

* No violation was found.
* At p=5 the range is 5 times the threshold 600, and it contains natural dual pairs above the threshold: at R=1987,
  `N=2484=2²3³23`, M=2 has the roots `r=23/27` and `s=54/23`, which is (1) with u=23, t=27, C=2 and J=2, where C|J.
* The ceiling `p³` is far from sharp in these data (every nondual R found is `≤p²`). The note does not claim sharpness,
  and should not.

**Novelty and comparison (a required fix).**
* The note does not cite [RANKS](../../../notes/z135/RANKS.md):
  * RANKS §4 "Uncovered" says explicitly that the Y argument "leaves arbitrary overlapping, long roots at large R".
    PORCH §4 closes exactly the **globally signed** part of that gap, pointwise, with an explicit ceiling.
  * RANKS §5's second bullet ("all r agree up to the involution r↔M/r") is the X analogue, for almost all p with R<p,
    and it includes mixed signs.
  * RANKS §1 (Y needs R≤p for four-root packings) is the product-budget analogue.
* These three should be cited. The text should also say that §4 is pointwise and Y-only, and does not cover mixed local
  signs. Mixed signs at large R on Y remain open: neither RANKS nor PORCH covers them.
* "Involution test" is used without definition. Cite VEER §2 or ALLOY (2), or define it.

## 2. §5 (forcing the dual pair): construction, tautology versus supply

**Algebra (✔ by hand and by the replay).** Take (1) with `A=1`, `B=C`, so `R=u²+Ct²`, together with `(u,Ct)=1`,
`(ut,CJ)=1` and C|J.
* For d|C: `r_d s_d=M_d`; `r_d²/M_d=u²/(Ct²)≡−1`; `r_d≡−s_d`.
* The costs are `B(r_d)=dut` and `B(s_d)=(C/d)ut`, and `B(M_d)|C` because `|c−2k|≤c`. Hence both individual budgets
  are at most `C·C·ut`, which divides `N=CJut` iff C|J.
* `r_d≠s_d` because the residues are opposite. Both are fractional with numerator and denominator greater than 1,
  given u,t>1.

**Tautology versus supply.** This is the point the note should spell out more sharply.
* *Tautological:* `s=M/r` is always a root of opposite global sign. The payment word of every dual pair is
  `r/s=r²/M`, i.e. **the same doubled word as a single root**.
* All divisors d give **one and the same word** `u²/(Ct²)`, since d is just the rescaling `r→r/d, M→M/d²`. The
  "for each divisor d" family therefore adds no new candidate payment.
* *Supply:* the only non-tautological content is the simultaneous funding `B(M)B(M/r)|N`.
  * At M=C it is exactly C|J.
  * Over the rescaled family the condition is weaker: it suffices that every prime exactly dividing C, to the first
    power, also divides J. Primes with `v_ℓ(C)` even or at least 3 need nothing from J.
* "Arbitrarily many copies of its reserve" (`C^m|J`) is a cosmetic strengthening. The overrun of the word is exactly ut,
  which is coprime to J, and no amount of reserve budget touches it. §0 currently reads as if extra reserve copies were
  progress. They are not, and the note should say so.
* At these labels no payment exists at all, because `R>p²+1` (§2). So "need not pay" in §0 understates the case: it
  should read "cannot pay at those labels".
* Theorem 4 then says that above `4p²(p+1)` this tautological pair is the **only** globally signed two-root pattern.
  Read together, §§4–5 say that the individually funded relaxation adds nothing beyond the doubled word at large R.
  That is a correct and useful scoped barrier.

**The proof of §5, checked.**
1. **The 2-adic conditions.**
   * The 2-part of `4C^{m+1}` is `2^{m+3}`.
   * `i≡1 (2^{m+3})` gives `(p^i+1)/2≡(p+1)/2 (2^{m+2})`.
   * `e≡1 (2^{m+2})` gives `ℓ^e≡ℓ`, and `f≡1` gives `T≡b≡3`, so `T²≡9`.
   * The congruence reduces to `ℓ≡−((p+1)/2)(9p²)^{−1} (2^{m+2})`.
   * At p≡1 (8) this is `≡3 (4)`. ✔
   * Compatibility with `(ℓ/p)=−1` follows from CRT and Dirichlet. ✔
2. **The ℓ part.**
   * By reciprocity, `(p/ℓ)=−1`, so `e₀≥1`.
   * By lifting the exponent, `⟨−p^v⟩` mod `ℓ^K` is the subgroup `1+ℓ^{e₀}ℤ`.
   * The target `1+Cp²T²≡1 (ℓ^e)` lies in it because `e≥e₀`. **This step is not stated in the note: add it.**
   * For odd n, `(−p^v)^n=−p^{vn}` gives the desired congruence. ✔
3. **The b part.**
   * `(p/b)=−1` gives `f₀≥1`.
   * By lifting the exponent, `v_b(p^i+1)=f₀+v_b(i/w)=f₀+v_b(n)`, because `b∤v` (since `b>ℓ`) and `b∤w`.
     **State `b∤v`.** ✔
   * `ℓ∤w` follows from `b≡−1 (ℓ)`. ✔
   * The CRT conditions on n are moduli `2^{m+3}`, `ℓ^K`, `w` and `b^{f−f₀+1}`, which are pairwise compatible. ✔
4. **The seed.**
   * `q=(p^i+1)/(CT)∈ℤ`, since `ℓ^e|p^i+1` is forced by the ℓ part.
   * `v_b(q)=0`.
   * `(T,J)=1`, because `v_b(p^i+1+Cp²T²)=f`.
   * `p∤J`, because `4CTJ≡1 (p)`.
   * `4J>p²`.
   * `C^m|J`, since `(C,T)=1`.
   * `(ut,C)=1` follows from `(st,J)=1` and C|J. ✔
5. **Avoiding p-local triples, mod 8.**
   * The step is `Q=4p^h a_k a_l J R_k R_l−p^{e_j}R_j`, and `2|J` (from `C^m|J`, C even, m≥1), so
     `Q≡−p^{e_j}R_j (8)`.
   * Stripping the p-powers multiplies by `p^{±·}≡1 (8)`.
   * So the tracked root alternates between `±3 (8)` and is never 1, whereas a p-local triple needs all roots equal to 1. ✔
   * Replay: the first 4 steps of the §1 path at both built parameter sets give (s,t) mod 8 =
     (3,7),(7,5),(5,1),(1,3). The tracked root is 3,3,5,5, as claimed.

**Replay of the construction (EVIDENCE; `t5.py`, `t5c.py`, `t5e.py`).**
* My independent parameter builder followed the proof's prescriptions literally:
  * p=41, m=1: ℓ=3, b=179, e=f=e₀=f₀=1, C=6, T=179, n=i=2225.
  * p=17, m=1: ℓ=7, b=139, C=14, T=139, i=16353.
* For both I checked exactly: `CT|p^i+1`, `(q,T)=1`, `v_b(p^i+1)=f`, `4|p²T+q`, `C^m|J` (v₂(J)=5 or 1, v_ℓ(J)=1),
  `(T,J)=1`, `p∤J` and `T≡3 (8)`.
* The full recurrence to (1) is **not** feasible at these parameters. J is of size about `p^i/(CT)`, and each pivot
  multiplies the entries by about `4BJ/p²`, so the final u,t have about `i²` digits.
* As a substitute, I found 19 instances of (1) with C|J at p=41, i=5, among the divisor splits of `p^i+1`. On each I ran
  the full recurrence and asserted every §5 dual-pair claim:
  * funding of both roots for every d|C, `B(M_d)|C` and the exact costs dut and (C/d)ut;
  * opposite residues and fractional representatives;
  * overrun exactly ut, and `u>pt`.
* Example: C=6, T=1, R≈10³⁰.
* An m=2 instance was not built. The smallest i found was about 2·10⁴ at p=41, and about 10⁸ or more at p=17, 73 and 89.

**Label.** PROVED rel. Dirichlet (for ℓ and b), lifting the exponent, and HSUPPLY §7 for the canonical-label induction
(HSUPPLY was not re-audited). This is consistent with §0's Label line. §4 is elementary. ✔

## 3. Required fixes, by location

1. **§0, Further result (§§4–5).**
   * Replace "every hard p" with "every p≡1 (8)".
   * State the explicit bound `R≤4p²/T+4p³/(Tuw)≤4p²(p+1)/B(M)`, with threshold `R>4p²+4p³`.
   * Replace "need not pay" with "cannot pay at those labels (R>p²+1, §2)".
   * Add: "the dual pair's word is the single-root doubled word `r²/M`; extra reserve copies do not touch its overrun ut."
2. **§4, first paragraph.**
   * Cite RANKS §§1, 4 ("Uncovered") and 5 (second bullet), and say what is new: pointwise, Y, every p, globally signed,
     with an explicit ceiling.
   * Define or cite "involution test".
   * Restate that mixed local signs at large R on Y stay open.
3. **§4, proof.**
   * State `gcd(N,R)=1` and that R is odd (needed for the units and for −1≠1).
   * State `|wV−uZ|≤uwVZ` in the |D| step.
   * State `L≤3p²/a` in the F step.
4. **§5, statement.** Note that all d give the same word `u²/(Ct²)`, i.e. one candidate and not a family. Also note
   that the dual exception occurs naturally (example: p=5, R=1987), so §5's content is uniformity (every p≡1 (8),
   arbitrarily large R, any m, p-local avoidance), not existence.
5. **§5, proof.**
   * Add "the target is ≡1 mod ℓ^e with e≥e₀, hence it lies in ⟨−p^v⟩".
   * Add `b∤v` (b>ℓ).
   * Add "J even since C^m|J, 2|C, m≥1".
   * Add "T≡3 (8) uses m≥1".
6. **Notation.** In §4, u, w, T, K, D and m clash with §0 (the payment word w), §1 (the root u), §3 (T, K, D) and §5
   (`w=(b−1)/2`, `T=b^f`, m copies). Rename the §4 variables.
7. **§0, Review line.** Add this review, with its coverage as pinned below.

Optional: add an empirical note that the ceiling `p³` is not sharp (nondual R ≤ p² in the replays), and a FRONTIER §6
merge line under RANKS' root cause: "individually funded, globally signed two-root relaxation on Y: ceiling
`4p²(p+1)/B(M)` except the tautological dual, whose word is the doubled word (PORCH §§4–5)."

## 4. Coverage pinned

* **Checked:**
  * every inequality and identity of §4, by hand;
  * every congruence and valuation step of §5 and its import of §3, by hand;
  * the §4 exhaustive replay at p=5, 13, 17 (ranges above);
  * the §5 parameter builder and seed at (41,1) and (17,1);
  * the first 4 steps of the mod-8 tracking;
  * full dual-pair assertions on 19 small instances of (1) with C|J.
* **Not checked:**
  * the full §1 recurrence at the §5 parameters (infeasible);
  * an m≥2 instance;
  * a random-orbit simulation of the HSUPPLY §7 induction (I checked only the logic);
  * HSUPPLY, LADDER and RANKS themselves;
  * §§1–3 beyond what §5 imports;
  * an external priority search;
  * Lean.
