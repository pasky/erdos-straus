# Hostile cross-lab review: z136 LOOSEN (`notes/z136/LOOSEN.md` at `c44db6aeb`)

Reviewer: Opus (Claude), independent of the Astra author. Object: the lane note only (the diff `fe0055107..c44db6aeb`
touches only `notes/z136/LOOSEN.md`; there are no scripts or data). Interfaces read: ALLOY §4 and OFFSET §§1–4 at the same commit.

**Verdict: ACCEPT-WITH-FIXES.** The fixes are wording, scope and notation only; none changes a claim. I found no
mathematical error, so there is no CLAIMED ES proof and no major flaw. **Triage confirmed:** BARRIER-SCOPED / METHOD-CX,
STATUS delta none. Per AGENTS §3 that means a WAVES line, plus at most one merged FRONTIER §6 line.

## 1. What was checked and how

### 1a. Replayed by computation
Scratch directory `mktemp -d`; `uv`, `ulimit -v 2000000`, one process, each run under 1 s.

* **The author's 2521 script.** It reproduces exactly the paid lists X `{23,31,55,87,111,471,1583}` and Y `{15,27,35,83}`.
  It also reproduces the pair counts `6,0,2,0,0,2,0 | 0,0,0,0` and finds no M anywhere.
* **An independent 2521 engine** built from factorizations: coprime pair generation from prime powers, budgets as exponent
  vectors, residues computed via modular inverses, and the reserve tested as a residue set.
  * X paid list by brute force over **all** `R<p`, `R≡3 (4)`: identical.
  * Y paid list by brute force for `R<20000`: identical.
  * Y paid list by a second, independent inverse enumeration in the OFFSET §2 form (`m=AU≤p/2`, `K|4AU²+1`, `K≤p`,
    `R=(4AU²+1)/K`, then the payment checked directly): identical. This form covers every `R≤p²+1`.
  * Genuine pairs with `r≥s` (repeats allowed) and global sign: X `23:6, 55:2, 471:2`, all other rows 0. No pair admits
    `M≡−r²`.

  The 2521 certificate is therefore confirmed for **both X and Y**, under the note's definitions: genuine means both
  terms >1, the budget is `B(r)B(s)B(M)|Z`, the sign is global, r=s is allowed and M is unrestricted.
* **Controls**, each checked for budget, sign and the `r²≡−M` condition:
  * 2521, X, R=23, `(4, 7563, 53)`: ✓ (not genuine);
  * 409, Y, R=119, `(2/3, 2/3, 26)`: ✓ (a repeat; N=12168);
  * 3361, X, R=39, `(2/5, 5/3361, 17)`: ✓ (genuine, the budget is used exactly, σ=−1).
* **Constants.**
  * The root c and the values h, u: `c=6.105342, 4.066189`; `h=5.940223, 2.637479`; `u=.929726, .720848`. The
    identity `c−1=h(du−1)` holds to 1e−15. Uniqueness of the root holds because `log c−1+1/c` is increasing.
  * Restriction 2 exponent at `Q=L^5.95`: −0.0083.
  * Restriction 3 exponent minus 5.94: **−0.00239**. The note says `≪L^−.002`, which is correct but tight.
  * Rank-three exponent in §4 minus 11.88: −0.0471.
  * `3^(6/7)=2.564<√7=2.646`, and `19>7^1.5=18.52`.
* **Geometry in §3 and §6**, by exact enumeration over all difference directions and planes:
  * the maximum number of affinely collinear points in (6) is 3;
  * on the signed axes plus zero, every plane through ≥4 points passes through 0 and is a coordinate plane;
  * the maximum of `∑m_t log m_t` is `6 log 3` at direction (1,1) for d=2, i=1 (bound `3.5 log 7=6.81`), `3 log 3` for
    d=3, i=1 (bound 4.54), and `5 log 5` for d=3, i=2 (bound 9.08). All agree with the note.

### 1b. Hand-checked line by line
* **§0 payment algebra.** On X, `4/p−1/N=R/Z`; on Y, `4/p−1/(pN)=R/Z`. The two denominators `Z(1+w)/R` and `Z(1+1/w)/R`
  are integers because `uv|Z` and `R|u+v`. Every slot is a unit at R on both rows (`gcd(N,R)|gcd(R,p)=1`, resp.
  `4N≡1`). The F1 screen is correct: substituting `p=m²` gives `(l/R)=1` for every odd `l|N`, and 2 occurs only at
  `R≡7 (8)`. Hence `(−M/R)=−1`, which contradicts `r²≡−M`.
* **§1, the Y inverse completeness argument.** Rederived: `4Hav=pR+1` with `a+v=Rt` gives `k=4Hat−p=(4Ha²+1)/R` and
  `kv=pa+t`. Also `gcd(a,t)=1`. The bound `k<p` follows from `4Ha(v−a)>2`. Moreover `k|pa+t` already forces
  `k|4Ha²+1`, because `gcd(k,t)|p` and `k<p`, so the integer division in the script never produces a bogus R. The X list
  is complete because `p∤N`, so a used p sits in exactly one term.
* **§2, the local count (4)**, at outline level:
  * the largest-slot bound `Y≫P^.046` (`1/21>.046`);
  * the Selberg two-form sieve, with distinct excluded classes off `2RJm′`;
  * Rankin's `exp(−j)` saving on `P⁺(m′)≤Y^(1/j)`;
  * the `1/√W` from a fixed count via `x^i/i!≤e^x·O(x^(−1/2))`, uniformly in i;
  * Shiu in the classes once `.3A≥K`;
  * the normalization `R^(ρ−m)`.

  I did not re-derive the constants inside Shiu or Selberg.
* **§3.**
  * Class counts: the full surjectivity of the seven augmented or translated columns, and `H_R=2^ω(R)`.
  * Each degenerate case in the two- and three-equation lists, and its cost exponent at `Q≥L^5.90` resp. `L^2.60`.
  * The ALLOY elimination `4b²d²e²h₀+σ` and the zero analysis of `4a²d⁴e²h₀+σc²`, re-derived by substituting `p≡4N`.
  * The interface claims: the only zero in ALLOY §4 needs `d=1`; the OFFSET §2 zero and the §4 zero `J=0` force `c=1`
    (escape `r=V/2, s=1/2`). Genuineness therefore removes every escape, so the OFFSET and ALLOY counts apply to these
    tuples on all rows. OFFSET also covers `R>p` up to `p²+1`, which the unrestricted Y range needs.
* **(7)–(8).** The two geometric series give `(H_R/R^d)^u`. The W powers match the lower bound exactly:
  `(log Q)^b W^(−1/2)` on both sides. Hence T, with its W exponent, is a two-sided quantile order and not only a log-power.
* **§4.**
  * The square exclusion at `A>2K+1`.
  * The digit and subslot encoding of an arbitrary v. The copies are well defined because `B(v)|Z` and the sign is common.
  * The weight thresholds in restrictions 2 and 3 and in the rank-three count. The direction of each inequality is correct
    on the bad set: `θ<1` with ω bounded above; the F weights with `n₀+n₁≥.79W` and `n₁≤.006W`.
  * The rank-two affine argument: `τ` is a digit because of `h₀`; `|τ|=1` collapses all digits and contradicts F's long
    zero subslot; `l_r+l_s+2l_M=0` has exactly the five solutions `1,x^±1,y^±1`. `v/v₀` uses only short subslots, and
    the p exponents cancel because `j=λ·z_p`.
* **§5.**
  * (9)–(12): the tag normalization (11); the Poisson/Stirling evaluation, including the `O(log W)` shift, whose cost is
    `c^(−k)(1+o(1))` since `k²/W→0`; the Markov cuts (product cut ≈ `cδ/.0002`, the `I₀` count `O(log W)` against `√W`);
    and `μ≍K₀^(du−1)`.
  * (13): the inactive inequality, and the single-activation factors `1/(l−3)` summed as `e_n` with `λ+O(1/B)`.
* **§6.**
  * The pattern bound and the pivot costs.
  * Full rank via a unimodular basis (colours d, f with the zero colour).
  * The coset count (15): the second balance fixes the coset multiplicities, giving `7^n∏m_t^(m_t n/7)`.
  * The rank-d identity case: shared tags, the identity map, the squared ratio for ξ, and the Rankin divisor count
    `Q^.8 L^o(1)`, with total `L^(−.2h)`.
  * The modulus budget `<P^.07` for the transfer.
* **§7.** The valuation identities:
  * `|(t+a)/2|+|(t−a)/2|=max(|t|,|a|)` and `|t|+|t−b|=max(|2t−b|,|b|)`;
  * the minimum `max(|a|,|b|)+[|a|>|b|, a≢b (2)]`;
  * the squarefree support criterion;
  * the `q²≢1` escape rule for `M≡−1`, which moves r, s and M by `q, q, q²` with x and y fixed.

## 2. Stress points, and why they hold

1. **Finiteness of "the maximum" on Y, where R is unrestricted.** Every (1) gives a payment, and an ES solution set is
   finite (equivalently OFFSET's `R≤p²+1`). So the maximum is well defined. The note never says this (fix 3).
2. **Would a cleverer configuration beat T?** No. The upper bound counts every ordered factorization into seven slots,
   including prime powers, shared primes, the p letter and `M≡−1`. Degenerate ranks cost a power of L, and the tail is
   OFFSET/ALLOY with the escape removed by genuineness. Nothing outside (1) with a global sign is claimed.
3. **The tightest margin is restriction 3 (`L^−.0024`).** It is correct and positive. It depends on `c+.01` from
   restriction 2 and on the choices `.79/.9`. Any later retuning must re-verify it numerically.
4. **Theorem B could be vacuous.** It is not: `T/L^5.94=L^.00022 W^((b−1/2)/(du−1))→∞` (d=2; W exponent −1.745 for prime R), so the window
   `[L^5.94,L^5.95]` contains the typical maximum for large P. Above `L^5.95`, (8) makes B vacuous off `o(1)`. Onset is
   astronomically late, around `W≳10^5`, and the note does disclaim an effective onset.
5. **Use of the dependencies.** LOOSEN needs ALLOY's and OFFSET's *proofs*, not their statements, because those
   statements exclude rows carrying an escape. I checked that every zero branch in those proofs needs a unit entry: `d=1`
   in ALLOY, `c=1` in OFFSET §§2 and 4. So the counts transfer to genuine tuples on every row. The two notes still rest on
   their own ACCEPT-WITH-FIXES reviews; I did not re-audit them beyond the zero branches.
6. **The global-sign scope for composite R.** The 2521 script tests exactly `R|ad∓bc`. Mixed-sign pairs at 55, 471 etc.
   are out of scope, and the note says so.

## 3. Required fixes, by location

1. **§0 Result.**
   * Say that Theorem B holds "off a relative `o(1)` of p in each dyad" and Theorem A "off a proportion η". As written,
     the sentence reads as pointwise.
   * Replace "if M can be chosen last" / "if M itself pays" by "for `M≢−1` (equivalently, the unrestricted maximum)" /
     "for `M≡−1`".
   * Define "label" (=R) and "disjoint" (`B(r)B(s)B(M)|Z`) at first use.
2. **Notation, §§1, 3, 5–7.**
   * The letters c, b, h, d each denote both a slot (`r=a/b, s=c/d, h₀`) and a constant: the root c, the exponent b in
     (2), the height h, and the equation count d (§3 even introduces `d_*` and then reverts). In addition δ is both the
     sieve parameter and the digit.
   * Rename the constants (e.g. `κ, β, η_d, e`) or the slots. As it stands, (7)–(8) and the §3 relations are hard to
     audit.
3. **§1, Theorem A.**
   * State why the maximum exists on Y (fix-2 reason above).
   * Give the W exponents numerically, e.g. prime R: `W^−1.745` (d=2), `W^−1.290` (d=3); composite: `W^−0.582` (d=2), `W^+0.127` (d=3).
4. **§3, "Above the polylog range".** Attribute the bounds correctly: ALLOY §4 gives a cumulative `≪P(log 2P)^C/T^(1/3)`
   on X, and OFFSET (2) gives `P(log 2P)^6 Q^−.0002` per dyad on Y. The current sentence assigns the per-dyad OFFSET form
   to "either row". This does not change the conclusion.
5. **Label / Review.**
   * Keep "PROVED rel." but add "proof given at outline density in §§2, 5–6 (Shiu/Selberg constants, covariance excess,
     sieve-to-primes transfer)".
   * Update Review to "internal hostile cross-lab Opus (`data/z136/xreview/REVIEW_LOOSEN_OPUS.md`)".
   * Merge the duplicated "Mertens" in the Label list.
6. **§1, 2521 block.** Note that the completeness of the Y list rests on the inverse argument; it was independently
   reproduced here by brute force below 20000 and by the OFFSET-form inverse search. Have the script print the X and Y
   lists themselves, not only the counts. Optional: say explicitly that r=s is included in the "counting r≥s" counts.

## 4. Not checked
* The explicit constants in Shiu, Selberg and the fundamental lemma.
* The Bombieri–Vinogradov/Cauchy bookkeeping, beyond the modulus and multiplicity budget.
* The divisor-weighted excess estimate after (13) in detail.
* The "six hard classes" persistence.
* The RADIAL comparison (`L³/W, L³`).
* Whether STEEP's hypotheses are really unused.
* ALLOY and OFFSET beyond their zero branches.
* Priority and novelty.
* No asymptotic statement was tested numerically; that is not feasible at these onsets.
