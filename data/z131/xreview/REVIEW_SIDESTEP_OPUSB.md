# REVIEW_SIDESTEP_OPUSB — independent hostile review of z131 SIDESTEP (`4a6e06976`)

Reviewer: Claude Opus (Anthropic), side agent `z131-rsidestepb`. Author lab: GPT Astra, so this is a cross-lab review.
Object: `notes/z131/SIDESTEP.md` at `4a6e06976` (99 lines; the commit touches only this file). The range `a0563abc2..4a6e06976` adds
**no** SIDESTEP scripts or data. Its other files belong to other lanes and were not reviewed.

**Verdict: ACCEPT-WITH-FIXES**, as a NULL conditional reduction. The implication (H) ⇒ (1) ⇒ REACH (B) holds in outline, and
I checked it by hand. The label wording, the name of the hypothesis and the §4 interface analysis need fixes. The note
understates how strong (H) is: it contains a binary prime-pair correlation of Hardy–Littlewood type (§B1 below). Nothing
here claims ES or a third decrease outright, so there is no CLAIMED item and no alert to the parent.

## A. What the note claims, restated

The setting is fixed p, a REACH (B) count cell Φ (F-profile t, c-profile v), c uniform in V, and multipliers
`s∈(S/2,S]` with `S=L^.68`. The labels are the `R=2^d` squarefree products e of the first `d=min(vw,⌊.9w⌋)` M-primes of c.
A pair (s,e) succeeds when three things hold:
* `n_s=4cs−1` has an exact small-prime pattern: no prime ≤S, exactly ⌊w⌋ M-primes and one prime per band in (S,Z], all
  split for `−pe`, and nothing else;
* the cofactor k is prime;
* `χ(n_s)=−1`.

Reciprocity then forces `λ_e(k)=1`. The note centres the positive weight as `A_s+E_s`. Under the off-diagonal bound (H),
Chebyshev gives (1), the exponent REACH (3) asks for, and hence REACH (B).

## B. Substance

### B1. What (H) really is (main critique)
In the single convention `E_s = I_s N_s [ (P₁(k_s)/c_Z − 1) − P₁(k_s)χ(n_s)/c_Z ]`, where `N_s=∑_e M_{se}`. Expanding
`E_sE_u` for s≠u gives the untwisted term

    N_s N_u (Λ(k_s)/c_Z − 1)(Λ(k_u)/c_Z − 1),

which counts c for which **both** linked forms `n_s=P_s k_s` and `n_u=P_u k_u`, with `u n_s − s n_u = s−u`, are a
Z-smooth part times a prime.
* This is a coefficient-averaged binary prime correlation of twin-prime type, centred at the rough model.
* There are also terms carrying `χ(k_s)χ(k_u)` on prime pairs, i.e. Legendre symbols of the quadratic `(4cs−1)(4cu−1)` on
  an interval of length `p^.05`.

How much precision (H) needs is set by the trivial scale of the off-diagonal, about `π S²a²` up to `L^{o(1)}`. The required
saving is `(Sa)/L^{.07}`, which is `L^{.055}` at v=.2, `L^{.263}` at v=.5 and `L^{.541}` for v≥.9 (replayed, §D).
* An upper bound of sieve quality (≤C·main term with C>1) therefore does **not** suffice. One needs the prime-pair
  correlation with constant `1+L^{−c}`.
* GRH does not supply this. Neither does any standard sieve, since the problem is parity-sensitive.
* The only route the campaign has is a Hughes-type determinant estimate (arXiv:2612.15815, unrefereed) with *c-dependent*
  labels. §4 itself shows that this is obstructed.

The note frames (H) as "one missing estimate" whose difficulty is "the dependence on the actual prime divisors of c". That
dependence is a genuine obstruction for the bilinear route. But even at **fixed** labels, the untwisted part is a
Hardy–Littlewood-type input. INTERSECT (1) covers only λ-twisted β (its β is `(−pg/k)k^{−σ+iτ}` on primes), so it does
not reach this part. The note's §0 and §4 should say this explicitly.

### B2. §4's "the anchor makes both lengths fit" is relative to the wrong floor for the untwisted part
§4 compares with INTERSECT's floor `M,N′≥x^{1/(2w²)}` and its §5 transfer. The untwisted prime-minus-rough piece is the
SIEVE §2.1 situation (`4e557c060`). There:
* the boxes are "both at least `z^{1/6}`";
* the admissibility argument uses "Z-roughness of β", the **short** rough variable q, while the prime-minus-rough
  coefficient sits on the long variable α.

In SIDESTEP the short variable `m=uP` (or `uPq`) is `X^{o(1)}` and **not** Z-rough. The cancellation would have to come from
the long rough variable k. That is a swap of roles relative to SIEVE §2.1, below its stated floor. §4 should list this as a
further obstruction, or justify the swap. I did not audit Hughes's internals, so I cannot say whether the swap is
harmless.

### B3. §4 third bullet: correct
If r|c with `r>4Y`, then `a′h′ = s n_u ≡ −s (mod r)`, which fixes `a′<r` given h′. Letting γ depend on c's hit list can
therefore read the band variable that is meant to be eliminated. I verified this by hand. It obstructs one proof strategy;
it does not falsify (H).

### B4. The implication (§1): checked, sound
* **Reciprocity.** For odd prime `r|c`: `(r/n_s)=(n_s/r)(−1)^{(r−1)/2}` because `n_s≡3 (4)`, and `n_s≡−1 (r)`, so the
  product is 1. With `p≡1 (4)` this gives `(−pe/n_s)=−χ(n_s)`. Multiplicativity then gives `λ_e(k)=1` whenever all other
  factors are split. Replayed on 52,924 random toy instances (p≈10⁶, `n_s=P·k`) with zero violations (§D).
* `N′=Pk` (or `Pqk`) is squarefree with `q≠k` by size, and `gcd(N′,pe)=1`. So REACH (B)'s local condition holds with
  `⌊w⌋≥⌊.995w⌋` exact M-primes, `j≤L^.68` and `e|c` squarefree.
* Also re-derived:
  - `P≤X^{o(1)}`, from `(w+K)L/exp(w^.98)=o(L/w²)`;
  - `J≪w²` and `P₁(k)/c_Z≈e^{−γ}w²`;
  - every band and M-prime lies in `(S,Z]`. Here `log S=.68w ≪ exp(w^.7) ≪ L/exp(w^.98) ≪ .05L/w²`.

### B5. Moments (§2): diagonal and rank claims hold in outline
* **(2).** The `a_e` and `π` exponents re-derive by hand, including the `−w^.98` correction from `η`, which is
  `L^{−w^{−.02}}=L^{o(1)}`.
* **"Rank".** For fixed s the successful e form an affine F₂-subspace (m equations in d unknowns). Its size has second
  moment `∑_e a_e + ∑_{e≠f} a_{ef} ≈ a + a²`, because `λ_e` and `λ_eλ_f=(e△f/·)` are independent nonprincipal characters.
  Since `a=L^{(min(v,.9)−1)ℓ}<1`, the claim "no second full factor R" is correct.
* **GRH uniformity.** The conductors are `≤exp(dL^{1−η})` and the primes start at `L^{10⁹}`, so
  `√y log²(qy)` is ample.
* **Off-diagonal unsigned part.** It reduces to a joint no-hit ratio of `1+O(1/S)`: label classes for s≠u are distinct
  mod r>S, and register/label disjointness comes from the `1+64pgs²` exclusions. Since `S≤L`, these exclusions cover all
  the s used. The I-factors factor out of the centred sum.
* **Not checked line by line:** the subset-inversion transfer, the mixed anchor expansion and the bookkeeping of the
  `O(L^{−80})` errors. These are adapted from MANY §3, which has had no review.

### B6. The Chebyshev step (§3) and the exponent bookkeeping: checked
* Failure mass `≤πL^{.07+o(1)}/(Sa)+O(L^{−7})` with `Sa=L^{.68−ℓ+min(v,.9)ℓ}`.
* `min_{v∈[.2,100]}(𝒟(v)+min(.9,v)ℓ)=.5`, attained at v=.5.
* The saving is `.41685 > .405`. The real margin beyond the stated `.07` loss is only **`.0119`**, so (H) can be weakened to
  `L^{θ}` for any `θ<.08185`.
* By size of the cell alone, (H) is needed only where `𝒟(v)≤.405`, i.e. `v∈[.2489, 2.027]`. Outside that range the cell
  is smaller than the REACH (2) budget.
* The per-pair `≪L^{−15}` remark is a correct sufficient condition: `S²L^{−15}⊂O(L^{−10})`.
* The sieve lower bound for `∑I_s` (fundamental lemma to `S^δ`, bounded differences with `∑(S/r+1)²≪S^{2−δ}`, full
  period `e^{O(S)}=X^{o(1)}`) is fine.

### B7. What can be deduced **without** (H)
* §2, (3) and §3's sieve stand on their own (relative to GRH and the adapted MANY transfer).
* Reviewer's sketch, not in the note. Under GRH the first moment `𝔼1_Φ∑_s(A_s+E_s)` should be `≍πSa/log S`: primes
  k in progressions to moduli `X^{o(1)}` with χ-twists mod `p·4sPQ` and local masks via the same majorant. Since `A+E≥0`
  and pointwise `A_s+E_s≪w⁴I_sN_s`, Paley–Zygmund would then give a success proportion `≥L^{−o(1)}` in **every** cell.
* That is far from REACH (B), which needs failure fractions `≤L^{𝒟(v)−.405}` inside the adversarial arrival sets. By
  REACH (5) a failure set of near-full cell size can absorb all landings. So without (H) there is no third decrease, and
  no weaker variant of (H) of sieve quality helps. The note's scope line is accurate on this point.

### B8. Falsifier and sanity considerations
* I found no deterministic correlation that would make (H) false. Given `M_{se}=1` one has `χ(P_s)=(−e/P_s)`, but the
  `χ(k)` factor still averages out under GRH. No identity ties `χ(n_s)` to `χ(n_u)`.
* The prime-vs-rough centring is exact on the support: k is Z-rough, and the Buchstab error at `u≈w²` is negligible.
* F1–F4 are consistent. At a square p, `χ(n_s)≡1`, so the weight vanishes.
* The o(1) losses are of order `w^{−.02}` against a margin of `.0119`. The onset is therefore astronomically large. This
  matches "No effective onset", but it is worth saying.

## C. Form

* **Label.** "§§1–3 PROVED relative to …" can be read as proving (1). §1 contains (H) and the conditional (1).
  - Fix: "The implication (H) ⇒ (1) ⇒ REACH (B), together with (2), (3) and the §3 sieve, is PROVED relative to …; (1),
    (B) and the third decrease are CONDITIONAL on (H)."
  - Add that the chain also rests on REACH, MANY and MESH. All three say "Review: none".
* **Name clash.** MANY §2 already has a hypothesis called "(H)" (the INTERSECT input), and REACH (A) depends on it. Rename
  SIDESTEP's hypothesis, e.g. **(H_ss)** or **(SM)**.
* **Dead links.** None of REACH, MANY, WIDE, MESH, SIEVE, INTERSECT, COVER or CHARGE@`7af65bd99` is an ancestor of
  `4a6e06976`, so the relative links are broken in this tree. Either name the branches (`side-agent/z131-reach` etc.)
  next to the hashes, or require the export to merge those notes first.
* **§0 Result.** "more than .07 in the exponent to spare" is ambiguous. State "(H) may lose up to `L^{.0818}`; margin
  `.0119` beyond `.07`".
* **Minor.** `1_Φ` in (H) is redundant, since E is already set to zero off Φ. Harmless.

## D. Independent replay (scratch `mktemp -d`, uv, `ulimit -v 2000000`, 90 s, one process; under 5 s)
* **Jacobi identities.** 200,000 random `(p≡1 (4) prime ≈10⁶, c, s, e|c odd squarefree)`:
  - `(e/n_s)=1`: 0 failures;
  - `(−pe/n_s)=−(n_s/p)`: 0 failures.
* **Implication.** On the 52,924 instances with `n_s=P·k`, k prime to exponent one, all primes of P split for `−pe` and
  `χ(n_s)=−1`: `(−pe/k)=1` held every time.
* **Constants.** `min(𝒟(v)+min(.9,v)ℓ)=.5000` at v=.5000; `.9ℓ=.6238`; saving `.416853`; margin `.011853`; maximal
  θ `.081853`. (H) is needed on `v∈[.2489,2.0267]`. `Sa` exponents are `.1255` (v=.2), `.3334` (v=.5) and `.6107` (v≥.9).

## E. Coverage

* **Read in full:** SIDESTEP; REACH (`454061169`); MANY (`889501821`).
* **Read in part:** INTERSECT §§0–2 (`23d29bcd8`); SIEVE §§0–2.2 (`4e557c060`); z84 LIT_SCOUT §2 (headline only).
* **Not read:** MESH, WIDE, COVER, CHARGE, CORREL, Hughes.
* **Not checked:** the details of the subset-inversion transfer; the anchor-count expansions; the claim of
  `O(L^{−80})` per index pair; whether Hughes internals allow the role swap in B2; the B7 first-moment sketch.

## F. Required fixes by location

1. **§0 Label:** split it into the PROVED implication and the CONDITIONAL conclusion (C, first bullet). Add the
   unreviewed REACH, MANY and MESH dependencies.
2. **Throughout:** rename (H) so it does not clash with MANY §2 (H).
3. **§0 Result/Scope and §4:** state that (H) contains an untwisted, centred, linked prime-pair correlation (Hardy–Littlewood
   type, parity-sensitive) plus `χ(n_sn_u)` terms on prime pairs. It needs relative precision `L^{−.055…−.54}`; a
   sieve-quality upper bound is insufficient; it is not implied by GRH or by INTERSECT (1) even at fixed labels (B1).
4. **§4 second bullet:** qualify "the anchor makes both lengths fit" as relative to INTERSECT. Add the SIEVE §2.1 floor
   `z^{1/6}` and the role swap of the rough variable as an open obstruction (B2).
5. **Links:** add branch names or merge the dependency notes before export.
6. **§1/§3 (optional but recommended):** record the true slack (θ<.0818) and restrict (H) to the cells
   `v∈[.249,2.03]`. Optionally add B7 as a labelled remark on what holds without (H).

**Triage:** NULL (conditional partial descent), as proposed. STATUS delta: none. A WAVES line only. If FRONTIER §7 tracks
the REACH chain, record (H) there as a binary-prime-type open input, not as a "sign input".
