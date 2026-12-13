# Cross-lab hostile review R3a (Claude Opus): z103 `notes/z103/FOURIER.md` §§14–15 at 59d65a0f6

**Reviewer:** Claude Opus 5.5. This is an audit only; I originated nothing new.

**Assigned material:** `git diff b3c89aaf8 59d65a0f6`, a single commit. It contains:
- §0 and replay-text edits;
- the new §§14–15;
- `scripts/z103_fourier_parity.py`;
- `data/z103/fourier/parity.txt`.

**Baseline:** the R2c review (`de7b285f5`).

**Limits:** STOP was absent at the start and the end. All runs were bounded throwaways in `/tmp/z103d`.

## 0. Verdict

**ACCEPT. No mathematical error, no required fixes, two optional clarifications.**

**Prior required fixes from R2c are all applied:**
- F1: §0 label "3361 / II₁-zero statements CERTIFIED (inline finite check and script; rel. GEOM_LATTICE §7.2)", and §11 now says
  CERTIFIED and points to the script.
- F2: §12 now says "provided their forced lower points avoid X".
- R1: the §0 fibre-parity phrase carries "on boxes with feasible proper systems once their divisor images are known".
- The Review line cites R2c.
- The new replay-provenance sentences in §§6, 7 and 9 accurately describe what R1, R2 and R2b did.

**Replay.** `scripts/z103_fourier_parity.py` reproduces `parity.txt` byte-identically (0.2 s).

| item | verdict | check |
|---|---|---|
| definition of `N_y(k)` (unordered coprime complementary opposite pairs) and `N_y^<` | sound | |
| detector equivalence: some strict subbox has an odd occupied negative-label fibre ⇔ `N_y^<≢0` | correct | re-derived both directions; 8089/t=3 cancellation example confirmed |
| Boolean / multilinear evaluation and recursive partition to an actual pair | correct | `N_y` is multilinear (one `T_{i,k_i}` per prime) |
| (9) at prime t: `N=M+Tr*(∂F)` over F̄₂ | correct | derived from the char-0 identity `#unordered=2^{s−1}/h+(1/h)Σ_pairs A(χ)`, with `h` odd; **independent GF(2^m) implementation**, t=7,11,19,23,31,43,47, 60 random boxes with random Boolean weights each: 0 mismatches |
| `Tr*(Z²+Z)=0` (Frobenius-equivariant Z); sufficiency of `M=1` | correct | |
| (10) composite: `N_y=[y,y]B(1)+Tr*([y,y]∂F)`; `B(1)=M` for trivial P | correct | re-derived: `[y,y]B(1)=Σ_unordered(λ(u)+λ(v))`; the author's script checks (10) against direct unitary pairs at every monomial of every listed row (composite t=15, 27, 35, 39, 119, 143, 355, …); not independently re-implemented by me |
| Sylow correction: coefficient = `[y/c_j]∏_{i∈S∖j}(1+[c_i])`; vanishes for `\|S\|>1+Σ(2^{r_i}−1)`; elementary P ⇔ independent columns and target in their span | correct | Loewy length of `F₂[P]`; kernel-size count |
| §15 enumeration bounds: A `p≥(4e−1)uv−1`; I `(4euk−p)t=4eu²+1`, `k(4eu²−1)≤2up`, `euk≤2p/3`; exclusion of `p\|t` | correct | re-derived |
| §15 counts at 2521 and 3361 (A, I; all/prime parities) | correct | **independent enumeration**: A by a t-loop with factorization of K; I by a (e,u,c) parametrisation validated against a brute t-loop over `t<2p²` at 73, 97, 193. Exact match with the author's lists |
| 2521/I/t=83 has two strict boxes, e=47,53 | correct | K=52311=3·7·47·53: pairs (7,159), (3,329) |
| "no linear combination of the four global totals forces ES on every hard prime" | correct | all four totals are 0 at 2521 |
| odd-square controls (no hits, λ=0) | correct (script asserts) | |

## 1. Characteristic-two identities

**(9).** For P trivial, `H` has odd order `h`.
* Expanding `F`, each monomial `T^k` carries `Σ_{ordered coprime splits}χ(u/v)`. Each `T_{ij}` term contributes `χ^j+χ^{−j}`.
* `∂` multiplies `T^k` by `λ(k)`.
* In characteristic 0: `h·#ordered{u≡±v}=Σ_χ A(χ)=2^s+2Σ_pairs A(χ)`. Here `#ordered=2·#unordered`, because the splits are coprime with
  `L>1`.
* So `#unordered=2^{s−1}/h+(1/h)Σ_pairs A(χ)`. Reducing mod a prime over 2 (h is odd, and the pair sum is a rational integer)
  leaves the `2^{s−1}` term only at `s=1`. That is exactly `M=Σλ_i j T_{ij}`.
* Weighting by `λ(L)` turns projective equality into oppositeness, because opposite ⇔ labels differ ⇔ `λ(L)=1`.

So (9) holds. My independent GF(2^m) computation confirms it.

**(10).** For P nontrivial, use diagonal extraction plus orthogonality over O (`|O|≡1`).
* The halving step is handled by `B(1)`, which marks the left factor. Over ordered splits it counts `λ(u)`, i.e. the sum over
  unordered pairs of `λ(u)+λ(v)=λ(L)`.
* The remaining character pairs give `Tr*([y,y]∂F)`, with ∂ marking either side.
* The script's group-ring trace is correct: an odd-coordinate pair `{x,x⁻¹}` with `x≠1` contributes `Σ_{χ≠1}χ(x)=1`, and `x=1` is
  asserted absent because it cancels under swapping.

## 2. Strict-subbox detection equivalence

**The equivalence.**
* (⇐) A nonzero coefficient means an odd number of coprime complementary opposite pairs at a strict `L`, so `L` hits. Minimising
  gives a box whose hits are complementary, with one pair per fixed class (§11). That box has negative label and an odd occupied
  fibre.
* (⇒) Take an inclusion-minimal hitting box. Its coefficient equals the fibre bit, which is 1.

The 8089 example (`L=7·17` cancels; `L=17` survives) is confirmed in the replay.

**Optional O1 (withdrawn).**

> **Erratum (z103, reviewer correction in `REVIEW_FOURIER_R3B_OPUS.md` §0):** The equivalence below with infeasibility is false: at 8089/59 the corrected Gram tests are infeasible although no strict subbox hits. See `FOURIER.md` §14 for the correct equivalence with opposite columns in a proper block.

* The proper 2×2 tests fail iff some strict subbox hits:
  - a strict hit cancels to coprime opposite columns in a strict block;
  - conversely, if every strict subbox misses, the true measure is feasible.
* Hence `N^<≢0` **⇔ the proper system of K is infeasible**.

The detector therefore re-encodes, in characteristic two, the decision already made by the proper tests. Its content is the trace
form, not extra detection power. Saying so in §14 would prevent "mod-2 trace detects strict subbox hits" being read as a new
detection capability.

## 3. All-factor XOR bounds and §15

* **A chart.** `u+v≤uv+1` gives `p≥(4e−1)uv−1`, hence `euv≤(p+1)/3`.
* **I chart.**
  - `(4euk−p)t=4eu²+1`, together with `kt≥2u`, gives `k(4eu²−1)≤2up` and hence `euk≤2p/3`.
  - `t≡3 (4)` holds automatically in both charts, and I-rows exclude `p|t`.
* All loops in `strict_rows` are therefore exhaustive.
* The script also cross-checks each positive row against (10) and against parity of `len(odd)`.
* My independent enumeration, by different loops, reproduces every list:
  - 2521: A `{23:1, 31:1}`, I `{15:2, 27:1, 35:1, 83:2}`, all four parities 0;
  - 3361: A `{3:1, 39:1}` (all 0, prime-only 1); I nine levels (all 1, prime-only 0).
* The conclusion, that the global totals cancel (2521) and that copying the prime-level parity to the composite union fails (3361),
  is correct and correctly scoped as a stress test, not a census.

**Optional O2.** Now that this review exists, the §15 sentence "no independent review yet" should be updated.

## 4. Scope

* No claim concerns 8/p, R, positivity at composite n, or a nonzero evaluation at every prescribed p. The §15 "Missing step" says
  this plainly.
* Triage METHOD-CX, STATUS delta none (agree).
