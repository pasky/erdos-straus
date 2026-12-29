# REVIEW_UNROLL_OPUSD — hostile review of UNROLL R2 (§§8–10, focus §9–9.1) at `fdc4e0cea`

Reviewer: Opus 5.5 (Claude). Author: Astra (GPT). Target: `notes/z126/UNROLL.md` at `fdc4e0cea`, diff
`efe487c08..fdc4e0cea` (note + `scripts/z126_unroll.py`; there is no new data). Scope as assigned: R2 §§8–10, with the most
attention on the field, degree and effective-distribution arguments of §9–9.1 and on where ERH enters. §§7, 11, 12 were
checked only where §8's theorem depends on them, plus an arithmetic pass on §12.

**Verdict: ACCEPT-WITH-FIXES** (minor: notation and exposition). I found no mathematical gap in §§8–10. No CLAIMED
proof: the note correctly calls the final test (14) **unpaid**, and §11's counting warning correctly rules out completing
the frozen 401-prime profile at almost all p.
**Triage:** METHOD-CX / BARRIER-SCOPED for R2 is right. It is a conditional (ERH) supply theorem plus a counting no-go for
one frozen profile, so at most one FRONTIER §6 line. **STATUS delta: none** (agree).

## 1. Coverage: what I checked and what I did not

Hand-checked line by line:
* **§8**: the theorem statement; the sizes (F window from Ψ's support, `Ω(R)≤1613`, `(A+2B)/F≍p^{.0357}`); the (8) II
  assignment `(A,2B), g=C, e=F`; how (17) gives (13) and `M≡p/4 (d)`; the Jacobi sign; the mod-3 trap; the M² claims on
  both walks.
* **§7.1/§7.2** as used in §8: the tie zero at odd multiples of `(ℓ−1)/2`; `ℓ|u_j ⇔ λ^jα=±1`, one class mod `(ℓ+1)/2`;
  the parity criterion; the equivalence with (12) (via `2+α+α⁻¹=(1+α)²/α=2(v+c)/c`, in both directions); CRT compatibility.
* **§9**: E is Galois (the product of the conjugates is `8u²/p`); ramification only at 2 and p (for 𝔮∤2p, `v±c` are coprime
  with product `2u²`); Frobenius fixes c; the sign-independence of the square test; the reduction `(D/ℓ)=−1 ⇔ (m/ℓ)=1`
  on `ℓ≡3 (8)`; the digit choices at 3, 5 and w≥7 (hard classes are 1 mod 3 and ±1 mod 5); `F` is prime to `2W`; disjointness
  by ramification; (15), where the constant is explicitly `c₀=1/32`.
* **§9.1**: the means. I checked independently, by an inertia-group argument, that `E′∩ℚ(ζ_l)` is ℚ unless `m′|l`, and
  then it is `ℚ(√m′*)`, with mean `(m′*/ℓ)=1` on the passing set. I also checked the class-indicator identity
  `1_C=(|C|/|G|)Σ_ψ ψ̄(g₀)Ind_{⟨g₀⟩}^G ψ`, the twist transfer to Hecke characters over the fixed field, Dedekind ERH ⇒
  Hecke GRH (by factorizing ζ_L over F), the explicit-formula weight `√P(1+|γ+t|)^{-2}`, and the zero count, which gives an
  error `O_K(√P log^{O(1)}p)` uniform in `l≤p`, `|t|≤p²`.
* **§10**: the character expansion with four orthogonality denominators; Ψ inversion and truncation; the main-term size; the
  all-error exponent `.31+.15−399/802=−.0375`; the all-error block net saving `26/401−.05=.0148`. The regrouping (exact
  principal products as `H_j/φ(s)`) is valid because the principal sums mod `ds` equal the unrestricted ones (`Z<P/2`,
  `d>2P`). Also checked: the sieve parameter `.005/.0004=12.5`; the m′ omission/subtraction logic (including the 0-or-2
  multiplier when `m′=w_*`); deletion uniformity with ≥52 free positions per block.
* **§11** as used: Brun–Titchmarsh period interference; `λ^{(ℓ+1)/2}=(1+√2)^{ℓ+1}=−1`; `K_r` degree `2r(r−1)`; the bad
  Frobenius is τ, which is central (I verified commutation on generators); the four r-ranges; the counting warning.
* **§12**: arithmetic only. Interval disjointness; `1.5α−1.004≥.256>.25` at α=.84; Brun–Titchmarsh fraction `.335<.4`; error
  `p^{.516}` against `p^{.6785}`.

Independent replays (fresh `mktemp -d`, `ulimit -v 1e6`, every script under 1 s, own Python unless stated):
1. **Norm walk, hard primes** (the first three above 10⁵ and 753001): `X_{2j}=u_j(2u_j−v_j)`,
   `X_{2j+1}=u_j(2u_j+v_j)`, sum `4u_j²`, checked against recurrence (3) with N=2 for j=0..5, and backwards up to sign.
2. **(12) square test** on all ℓ≡3 (8) below 4000 with `(p/ℓ)=−1`, `ℓ∤2upD` (about 74 per p): the test is independent of
   the sign of c; α lies in the norm-one group; and, whenever λ has full order, α is a square ⇔ `2(v+c)/c` is a square
   (asserted, no failures). The square fraction is 29/73 to 38/75, consistent with an independent sign.
3. **§7.2 common factor, both parities, each p**: three ℓ satisfying all §8 tests (pairwise coprime `(ℓ+1)/4`, common
   parity), e.g. `{43,499,1123}` and `{19,283,307}` at 753001. CRT for j works. `H` divides `X_{2J},X_{2J+1}`, and `(2H)²`
   divides their sum. On the tie, `H` divides the pair at the odd lcm of `(ℓ−1)/2`, with `(2H)²` dividing the sum. This was
   all computed by matrix powers mod `(2H)²`.
4. **Tie identity (10)** exactly in `ℤ[√D]` for i=1..8 at each p.
5. **§8 Jacobi sign**: random toy products of primes ≡3 (4) with `(p/ℓ)=−1` at hard p near 10⁶. `(−2AB/F)=+1` exactly
   when the number of primes in AB is odd, and −1 when it is even (see F3).
6. **753001 / 2521 spot checks**: 19 divides the norm-walk pair at index −2 (period 20) and the tie pair at index 9
   (period 18); the order of λ mod 19 is 20; `3p+2=19·118895`, `g=4954`, and the triple sums to 4/p. At 2521, the pairs at
   indices 54/30/26 (gcd divisible by 159, sums by 318), `u,v=41,29`, and the (8) II triple with letters 2, 159.
7. **Author engine**, `small()` only (0.6 s, 36 MB): 2521 last separating modulus 1189, 9 obstructed pairs, the 20521
   controls. `corners()` (753001) was not rerun; R1 reviews A/B covered it.

**Not checked:**
* the 2521 cut by an independent implementation (author engine only);
* the standard machinery at textbook level only: linear-sieve constants, the explicit formula, the Lagarias–Odlyzko constant;
* LIULIFT/CORNERS comparisons and priority;
* §7.3's density claim beyond its reciprocity step;
* §12's first-bullet compositum disjointness, beyond a sanity read;
* no Lean.

## 2. Substance, and where ERH enters

* **ERH is essential and used correctly.** (16) needs square-root cancellation for primes `ℓ≍P=p^{1/401}` twisted by
  characters mod `ds` with `d≈p^{.05}≫P`. Individual primes cannot be equidistributed mod d, but products of 291/54/56 of
  them can. GRH gives `√P log(dP|t|)` even for moduli above the length, which is exactly what is used. The derivation of
  Hecke GRH from Dedekind ERH (factor ζ of the class field over the fixed field; no pole cancellation in the open strip) is
  correct. The other ERH uses: §11's GRH prime-ideal theorem for `K_r^τ`, `T<r≤√P/log⁶P` (a Hooley-type step, unavoidable),
  and §12's short-interval Chebotarev. The `K<r≤T` step needs only unconditional fixed-field Chebotarev, because those
  conditions do not involve p. That point is correct and worth keeping. Labelling "PROVED rel. Dedekind ERH (z99 §1, as
  reported Lean-checked, unrefereed)" follows the repository convention (z113 row 7).
* **Uniformity in K.** The lower constant (Ψ, w₀, 401, sieve) and the deletion constants are independent of K. All K
  dependence sits in `∏δ_i` and in the onsets, and `c₀` is absolute. So "choose K large, then p large" is sound.
* **(19) regrouping.** The naive mean/error split really does fail for one-error mixed blocks, which save only `P^{1/2}`.
  The fix is right: an all-principal product is s-independent, and every non-principal configuration has either a
  non-principal s-character (forcing all errors) or a whole d-block of errors (net `p^{−.0148}`).
* **Counting warning (§11).** I checked it: there are `≍x/(log x)^{401}` profile M's, a bounded number (`≤2·3^{402}`) of
  (5) labels per M, and a bounded number of rough divisors per label, and F determines p. It is sharp and honest. It makes the
  §8 theorem a partial-hit supply, not a route, as the note says.
* **Value challenge.** The "walk" content of §8 reduces entirely to Frobenius conditions on the auxiliary primes. The
  mod-d "prescribed part of the payment" is a product congruence, i.e. a CRT choice. So R2 adds no ES coverage. The note
  states this ("no assertion … that even one (14) succeeds"). The triage is correct and must not be upgraded.

## 3. Required fixes (by location)

* **F1 (§9, definition of m).** "Squarefree kernel of `D/2`" must be the **squarefree part** (`D/2=m s²`), not the radical.
  The Legendre reduction and `m≡1 (4)` need the former. For example, with `D/2=9q` the radical 3q gives the wrong symbol.
* **F2 (§§8–10 notation).** The unit "u mod d (local notation)" collides with the norm coefficient u, which is used in the
  same sections (`ℓ∤2upD`, `8u²/p`, the field E). Rename the unit (e.g. κ) throughout (13), (17) and the theorem.
* **F3 (§8 item 3 and "Why these particular constraints?").** State that the **odd** count `291+54=345` of primes in AB is
  forced. With an even count, `(−2AB/F)=−1` (replay 5). Since R divides `A+2B` gives `−2AB≡A²` mod R, (14) would then be
  impossible outright. The block sizes are not cosmetic; this is a falsifier screen for variants.
* **F4 (§9.1, one sentence).** Say explicitly that the twist is carried out on `G′=Gal(E′(ζ_l)/ℚ)`, which is a fiber product
  when `m′|l`, with H′ the (abelian) preimage of `⟨g₀⟩`. The argument is correct, but this is the step a reader will
  question.
* **F5 (§9, optional).** Note that if `√β∈ℚ(ζ₈,√p)` then `E=K₀` and the square test is forced by σ, so "a single value" means
  the realized one. Optionally give `c₀=1/32` explicitly.
* **F6 (§0 Review).** Record this review (D) and its coverage. Keep "R2 not formally checked".

No changes are needed to labels, scope or triage beyond the above.
