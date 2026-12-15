# REVIEW_QUAD — cross-lab hostile review of the z110 QUAD programme

Reviewer: Claude (Opus-family; other lab than the Astra author). Role: dedicated independent hostile reviewer, not author.
Base: `8167c131b`. Report updated at each meaningful pin; newest coverage first.

## Coverage table

| # | author pin (full SHA) | scope reviewed | verdict |
|---|---|---|---|
| 15 | `ca46fa01205107b74d88d5b1df00de20ea951024` | cumulative `notes/z110/QUAD.md` §§0–21, final delta (whole diff from base; from pin 14: exactly one added paragraph, "Shorter bound" in §18; no scripts or data) | **ACCEPT**: the added paragraph is correct (PROVED rel. z83 §10 for the transfer to U); all earlier verdicts carry over |
| 14 | `0b7ae4e55a84ca0f959cde1d6db32f261bf43b76` | cumulative `notes/z110/QUAD.md` §§0–21, "stable pre-final" (whole diff from base; from pin 13: 16 changed lines — §0 Label/Review, FIBRES pointer moved to `8ff5c523b`, one optional unused GRH paragraph in §8, wording in §21, a closing Assessment; no scripts or data) | **ACCEPT** as wording-only: no theorem changed; verdicts of pins 1–13 carry over unchanged (§§2–9 ACCEPT; §§10–20 ACCEPT relative to z110 BRAUER/HOLZER/FIBRES, not audited here; §18 ACCEPT; §21 light) |
| 13 | `8a6eb648dccb8010e6d57c781c7022ee1c5d9a76` | cumulative `notes/z110/QUAD.md` §§0–21 (whole diff from base; from pin 12: §0, one label line in §18, new §21; no scripts or data) | §0/§18 edits **ACCEPT**; §21 **LIGHT REVIEW ONLY** — logical skeleton checked, steps 2–4 (finite-precision local certificates) not line-checked; label CONDITIONAL (on an all-squares U-model embedded in a true-arithmetic host keeping P prime) is appropriate |
| 12 | `1a6d2096ccce46cefd5075b795373befc98944b9` | cumulative `notes/z110/QUAD.md` §§0–20 (whole diff from base; from pin 11: §0 and new §§19–20; no scripts or data) | **ACCEPT (relative)**: §§19–20 PROVED rel. the same inputs as §§14–17 (FIBRES §§1–4 at `58eb75d79`, BRAUER at `03abc1e43`; not audited here) and Wilmers for the IE₁ family |
| 11 | `792164de6729ca7f02537a4e8306d6c81f8fef7d` | cumulative `notes/z110/QUAD.md` §§0–18 (whole diff from base; from pin 10: §0 label and new §18; no scripts or data) | **ACCEPT**: §18 PROVED rel. z109 `MODEL` §2 (and §§3–4 for the all-squares remark) and ordinary Minkowski; independent of §§10–17 and of the all-squares hypothesis |
| 10 | `1b133b62df41ced88c48d2906d737b194e5be339` | cumulative `notes/z110/QUAD.md` §§0–17 (whole diff from base; from pin 9: §0, (F)/(I) now cited from z110 `FIBRES.md` §§1–4 at `58eb75d79`, small clarifications in §14, new §§16–17; no scripts or data) | **ACCEPT the QUAD-internal arguments**; §§14–17 are PROVED only **relative to FIBRES §§1–4 at `58eb75d79`** (read, mechanism of part 1 checked, part 2 depends on BRAUER §3 which I did not read; **not audited here**) and to §§10–11/BRAUER |
| 9 | `7d2e2585bfeb7131b71b27b440a01ef2e35292eb` | cumulative `notes/z110/QUAD.md` §§0–15 (whole diff from base; from pin 8: §0, clarifications in §§10–13, new §§14–15; no scripts or data) | **ACCEPT**: §14 formula (14) with `f = 1`, the unit corollary and the `m = ±2^j` case of §15 PROVED rel. §§10–11 (hence rel. BRAUER at `03abc1e43`); everything using (F) or (I) is CONDITIONAL on them, as labelled; v1, v2, v4 of pin 8 applied |
| 8 | `fb32767b72baea24abf4a215f347cb67c0488694` | cumulative `notes/z110/QUAD.md` §§0–13 (whole diff from base; from pin 7: §0, one Scope sentence in §8, new §§10–13; no scripts or data) | **ACCEPT** §§10–13 as PROVED **relative to** z110 `BRAUER.md` §§1–2,6–7 at `03abc1e43` and `HOLZER.md` §3 at `467966872` (read for applicability, **not audited here**) and standard pro-2 / Brauer-group inputs; requests v1–v4 (labelling/scope), none blocking |
| 7 | `6b4eaf5c74fc97118429c9f15b13c6cf11269acd` | cumulative `notes/z110/QUAD.md` §§0–9 (whole diff from base; from pin 6: §0 review line, one sentence in §6, §8 prime-input paragraph; no scripts or data) | **ACCEPT** (c1 fixed: padded smooth modulus is the primary Chang citation; no mathematical change; no open requests) |
| 6 | `20d55a6db10bf2255ae765f1823499429367b81b` | cumulative `notes/z110/QUAD.md` §§0–9 (whole diff from base and from pin 5: §0, §7 widened to every `ℓ ≡ −1 (2N)`, `ℓ ≤ N^{49/20}`, §8 prime input from Chang Cor. 11 instead of GRH; no scripts or data) | **ACCEPT-WITH-ONE-FIX (c1, citation hygiene)**: §§1–9 PROVED rel. z79/z84/z83 inputs, ordinary ANT/CFT and Chang Cor. 11 (+ Wilmers for the §9 prime); no GRH, no Leopoldt |
| 5 | `53a3179a4979548e45bbed27cc0f891eb7c0fcba` | §0-only relabel over pin 4 (Result/Label split, second report pointer, exact prime input) | **ACCEPT** (no mathematical change; statements accurate) |
| 4 | `bc10ec3a3a75831741cdb50b3dd9b6e0c8cbc7d3` | cumulative `notes/z110/QUAD.md` §§0–9 (whole diff from base and from pin 3: §0, clarifications t1/t3/t4 in §§6,8, new §9; no scripts or data) | **ACCEPT**: §9 nonstandard-prime corollary PROVED rel. also Wilmers' PA-initial-segment theorem (as reported by D'Aquino 1997) and GRH via §8; §9 power-class version PROVED rel. §§4–7 (no GRH) |
| 3 | `b7ef80100653fe63ff8df67a9ba9fcbff01671cf` | cumulative `notes/z110/QUAD.md` §§0–8 (whole diff from base and from pin 2: §0, new §6 tower lemma, new §8; §§1–5,7 unchanged; no scripts or data) | **ACCEPT**: §§1–8 PROVED rel. stated inputs **including Dirichlet GRH** (used for one ordinary prime in §8); no Leopoldt hypothesis remains. Remarks t1–t4, none blocking |
| 2 | `f49d22ee5c95e9f6dd058183836a0fe13458a0ac` | cumulative `notes/z110/QUAD.md` §§0–8 (whole diff from base and from pin 1; no scripts or data) | **ACCEPT**: §§1–5,7 as PROVED rel. stated inputs; §§6,8 as CONDITIONAL on (L₂) and rel. Dirichlet GRH. Suggestions s1–s4, none blocking |
| 1 | `b237acdd2933ad49fb4c5a09360f1e2a79fa0bc8` | `notes/z110/QUAD.md` §§0–4 (whole diff; no scripts or data) | **ACCEPT-WITH-MINOR-FIXES** (m1–m5 below; none affects correctness); all five fixed in pin 2 |

Ancestry `8167c131b → b237acdd2 → f49d22ee5 → b7ef80100 → bc10ec3a3 → 53a3179a4 → 20d55a6db → 6b4eaf5c7 → fb32767b7 → 7d2e2585b → 1b133b62d → 792164de6 → 1a6d2096c → 8a6eb648d → 0b7ae4e55 → ca46fa012`: verified; all diffs touch only `notes/z110/QUAD.md`; `git diff --check` clean
for all fifteen. Ancestry of pin 1 from `8167c131b`: verified (`git merge-base --is-ancestor`). Diff `8167c131b..b237acdd2` touches only
`notes/z110/QUAD.md` (+86 lines). `git diff --check`: clean.

## Pin 15 (`ca46fa012`) — final delta: §18 "Shorter bound"

Diff from pin 14: two added lines (one paragraph). Claim: in condition 3 of §18 one may require `d² < P`. Checked: among
root certificates `(m, w)` with `m ≡ 3 (4)`, `1 ≤ m ≤ d`, `n + w² ≡ 0 (m)` (n ≡ 1 (8)), take m least (E₁ least-number
principle in IE₁). If `m² > n`, let r be the odd one of `w, m−w` (`r = m` if `w = 0`); then `n + r² ≡ 2 (8)` is divisible
by `2m`, `t = (n+r²)/(2m)` is a positive integer with `mt ≡ 1 (4)`, so `t ≡ 3 (4)`, and `t < (m²+m²)/(2m) = m`; r reduced
mod t is a root of `−n`, contradicting minimality. Hence `m² ≤ n`, strict for prime n, and `m < P` is coprime to P. The
statement with the open guard (`n = 8a+1`, `d = 4b+3`, `n + z² = hd`) and bounded output is `∀E₁`, so it transfers to U by
z83 §10; no primality is needed in the guard. ✓

**Verdict on pin 15: ACCEPT.**

## Final summary (pin `ca46fa012`)

| sections | content | verdict | relative to |
|---|---|---|---|
| §§2–4 | transfer lemma for ordinary orders; `n | Φ_m(z)`, `(n,m)=1` ⇒ `n ≡ 1 (m)` in U; odd order at every ordinary modulus | ACCEPT, PROVED | z79 Bézout, z84 LLL (both re-read), ordinary algebra |
| §§5–7 | ray lemma; tower lemma (no Leopoldt); Stepanov lemma for all `ℓ ≡ −1 (2N)`, `ℓ ≤ N^{49/20}` | ACCEPT, PROVED | the above + ordinary CFT/Kummer theory |
| §§8–9 | finite-support exclusion for `P−1`; Smith's dyadic split has both factors infinite; nonstandard prime divisor in IE₁; power-class test | ACCEPT, PROVED | + z83 §10 (U only), Chang Cor. 11 (padded modulus), Wilmers (as reported by D'Aquino) |
| §§10–13 | `π₁(R[1/2P])^{(2)} ≅ C₂*ℤ₂*ℤ₂`; `Pic R[√−P]` 2-divisible; dihedral tower split at ordinary primes | ACCEPT, PROVED-relative | z110 BRAUER §§1–2,6–7 @`03abc1e43`, HOLZER §3 @`5a54c535f` — **not audited here** |
| §§14–17, 19–20 | signed 2-adic specializations; four squareclasses mod `Py²−x²`; near powers; moving families | ACCEPT, PROVED-relative | §§10–11 + z110 FIBRES §§1–4 @`8ff5c523b` — **not audited here** (+ Wilmers in §20) |
| §18 | parity switch for three-square representations, with `d² < P` | ACCEPT, PROVED | z109 MODEL §2 (§§3–4 for the remark), z83 §10, ordinary Minkowski |
| §21 | host-prime inverse-Galois screen | CONDITIONAL; **light review only** | as stated in the note |

Independent work by the reviewer: blind reconstruction of §3 and of the tower lemma before reading the pins; line-by-line
checks of every section above except §21 steps 2–4; exact-arithmetic numerics for §2 (LLL balance), §7 (exhaustive over
w for N ≤ 64 over the whole widened window) and ordinary shadows of §§8, 16, 18 (scratch only, not committed).
Not done: audit of z110 BRAUER / HOLZER / FIBRES; re-derivation of z83 §10; any literature or priority check (offline);
the original PDFs of Smith 1993, Wilmers 1985, Chang.

Nothing in the note decides ES, the provability of ES in IE₁, or whether every odd prime has a quadratic nonresidue in
U / IE₁. The residual target isolated by §§16, 18 is the `∀E₁` statement "every prime `≡ 1 (8)` with a three-square
representation has one of type 2" (true for all 556 ordinary primes tested); if IE₁ proves it together with the existence
of a representation, all-squares primes are excluded. Neither is known.

## Pin 14 (`0b7ae4e55`) — stable pre-final (wording only)

Diff from pin 13 read in full (10 insertions, 6 deletions). (a) §0 Label: FIBRES now cited at
`8ff5c523bab9af8f3c5df5033d1fd472fb37ecbe`; I diffed FIBRES `58eb75d79..8ff5c523b`: the statements of Theorem parts 1–2
(the sources of (I) and (F)) are unchanged; the newer version adds clarifications and a new §6 that QUAD does not use.
(b) §0 Review line records my §21 coverage correctly as "light review only" at report `de6f26870`. (c) §8: an "optional
alternative, not used" paragraph restoring the GRH subwindow `N^{9/4} ≤ ℓ ≤ 2N^{9/4}` — correct as stated (verified under
pin 2) and explicitly unused; the unconditional route via Chang is unchanged. (d) §21: "quantifier-free" instead of
"open", an added remark that the embedding entails the universal theory of ℤ, the class-number paragraph now argues via
injectivity of the sign on a reflection subgroup; closing Assessment pointing to §18's certificate as the residual target.
No theorem, hypothesis or proof step changed.

**Verdict on pin 14: ACCEPT (wording only).**

## Pin 13 (`8a6eb648d`) — §21: what a true-arithmetic host would have to realize (conditional screen)

**Claim (CONDITIONAL).** If an all-squares U-model R embeds as an ordered ring into a model of true arithmetic in which P
stays prime, then for every finite 2-group Q generated by `c′` (an involution), `x′`, `t′` and every bound B there are
arbitrarily large ordinary primes p and Q-extensions of ℚ unramified outside `{2, p, ∞}` with prescribed local images
(`⟨c′,x′⟩` at 2, `⟨t′⟩` at p, complex conjugation `c′`, Frobenius of odd `q ≤ B` in a conjugate of `⟨c′,x′⟩`). Corollary:
cyclic quotients of order `2^j` of the class group of discriminant `−4p` killing the classes of the primes `≤ B`.

**Depth of review.** Light. Skeleton checked: (i) the Q-torsor over A is a finite table of elements of `R[1/2P]`
satisfying finitely many polynomial identities, which persist in the host; (ii) each local requirement is encoded by
finitely many ring conditions with witnesses in R (residue tables at `q ≤ B`; a real-closed-field open condition at
infinity; a simple-nonzero-root certificate for the isomorphism scheme `(U⊗V)^Q` at 2 and at P), hence persists;
(iii) with P prime in the host and larger than every ordinary bound, elementarity returns ordinary primes p;
(iv) connectedness because the local images at 2 and p generate Q modulo Frattini. I did not line-check the Hensel
bookkeeping of steps 2–4 (valuations `h, j`, approximation of ζ, uniformity in the residue characteristic).

**Assessment.** The label CONDITIONAL and the explicit "no claim about the status of these inverse-Galois targets" are
right. Correction of my own 22:30 remark in `QUAD.review`: I first said the targets are true in ℕ "by Chebotarev"; that was
too quick — in Koch's presentation of `G_{ℚ,\{2,p,∞\}}(2)` the Frobenius word `σ_p` depends on p through layers ramified
at p, so the targets are not plain Chebotarev conditions (already `2^j | h(−4p)` for infinitely many primes p is, as far
as I recall, classical only for small j; unverified offline). Heuristically they hold, so I expect no contradiction, but
§21 is a genuine (if conditional) test rather than a provably empty one. Triage: Assessment / BARRIER-SCOPED at most.

**Verdict on pin 13:** §§0–20 unchanged in substance (verdicts above stand); §21 CONDITIONAL, lightly reviewed, no error
found in the skeleton; **not** a full verification.

## Pin 12 (`1a6d2096c`) — §19 signed specialization on any 2-cover; §20 high-power moving moduli

* **§19.** For a connected finite étale 2-cover B of A with a `ℚ₂`-point δ (so `D ⊆ π₁(B)^{(2)}`) and its matched real
  point σ: if `(α) = f·d·J^N` with f supported at marked degree-one places over ordinary odd q, d invertible integral, a
  unit ideal over W at 2, and `−1` or `−P` an N-th power mod d, then `odd(δα) ≡ sign(σα)∏q^{m_q} (mod 2N)` (19).
  Checked: the character is the one of §17 (Kurosh factor of the identity double coset); the 2-adic invariant is computed
  with `α/j^N` (a unit over the semilocal algebra above W), j a unit at the δ-branch since `δα ≠ 0`, the other branches
  contribute 0 because the character vanishes there; for general d adjoin a root of `Z^N+1` or `Z^N+P` (both specialize to
  `ℚ₂(ζ_{2N})` at δ because `P₂ = 1`; no real points), use FIBRES part 1 componentwise, divide by the relative norm γ
  (positive at σ, odd part `≡ 1 (2N)` at δ). ✓ "Landing": units of `B⊗ℚ` go to `ℚ^×` with the σ-sign; integral ones to ℤ;
  units of B to signed powers of 2. ✓
* **§20.** `x ≡ 21 (32)` ⇒ `x² ≡ 57 (64)`, `x⁴ ≡ 49 (128)`, and by induction `x^k ≡ 1 + 3·2^{s+2} (2^{s+5})` (the
  squaring step needs `s ≥ 2`); with `P ≡ 1 (2^{s+5})`, `d = (P−x^k)/2^{s+2} ≡ 5 (8)`. In `B = A[t]`, `t^k = P`,
  `α = x−t`: `σα < 0`, `δα = x₂−1 ≡ 20 (32)` so `odd(δα) ≡ 1 (4)`, `B/(α) ≅ A/dA`; a root of `−1` mod d contradicts (19)
  at `N = 2` with empty f. Supplements give 2, −2. Two squares: `(α) = (α,d₀)(α,g)²` since locally
  `x^k−t^k = (x−t)·(k t^{k−1} + …)` with the second factor a unit. ✓
* **IE₁ family (rel. Wilmers).** `P > C` for a PA cut C (else C supplies a nonresidue with a witness-free refutation);
  `x_i = a(32i+j)`, a the odd part of `((64H)^k)!` in C: the `d_i` are odd, coprime to a and pairwise coprime (a common
  prime would divide a difference of k-th powers below `(64H)^k`); the greatest divisor b of `d_i` modulo which `−1` is a
  square exists by E₁-maximization; a prime q of `d_i/b` cannot divide b (one-step Hensel lift would enlarge b) and cannot
  have `−1` as a residue (CRT); so each `d_i` has a nonstandard prime divisor with `−1` a nonresidue, distinct for
  distinct i. ✓

**Verdict on pin 12: ACCEPT (relative to FIBRES/BRAUER as before, not audited here).** Still no contradiction with the
all-squares hypothesis and no bearing on ES.

## Pin 11 (`792164de6`) — §18: exact parity switch for three-square representations

**Claim (no all-squares hypothesis).** For a prime `P ≡ 1 (8)` of a U-model having at least one representation
`P = v·v` by three squares, TFAE: (1) both types occur (even coordinates both `0 (4)` / both `2 (4)`); (2) some positive
`d ≡ 3 (4)` coprime to P has `−P` square mod d; (3) the same with `d < P`.

**Verification (every computation redone).**
* 2 ⇒ 1: `e = (1+v/r)/2` is an idempotent of left multiplication mod d (`v² = −P ≡ r²`), of trace 2, hence of rank 2 at
  every maximal ideal over d (ranks 0–4 with trace 2 in odd residue characteristic, including 3); so
  `L = {Q : vQ ≡ rQ (d)}` has determinant `±d²`. `d | N(Q)` on L (`2P·N(Q) ≡ 0`), and by polarization (d odd) the form
  `⟨,⟩/d` is integral, positive, unimodular of rank 4; by z109 MODEL §2 it is R-equivalent to an ordinary one, which
  represents 1 (Minkowski: `2π² > 16`). So `N(Q) = d` for some `Q ∈ L`; `w = Q̄vQ/d` is integral, pure, of norm P. Q has
  three odd coordinates and one even (`d ≡ 3 (4)`), so the rotation matrix is odd on the diagonal and `≡ 2 (4)` off it; the
  odd coordinate of v stays odd and each even coordinate changes by 2 mod 4; division by odd d preserves the classes
  `0, 2 (4)`. ✓
* 1 ⇒ 3: with odd coordinates in different positions `v·w ≡ 2 (4)`; sign so that `v·w < 0`; `h = P+v·w = ‖v+w‖²/2`,
  `0 < h < P`, `h ≡ 3 (4)`; `g = cont(v+w)` odd, `U = (v+w)/g`, `d = h/g²`, `U·U = 2d`, `v·U = gd`;
  `U×(v×U) = (U·U)v − (U·v)U ≡ 0 (d)` gives `v×U ≡ rU` via a Bézout row of the primitive U;
  `v×(v×U) = (v·U)v − PU ≡ −PU` gives `r² ≡ −P (d)`. `d < P` is coprime to the prime P. ✓
* "Meaning": at an all-squares prime a type-0 triple exists (two squares, `4 | b`, padded by 0), while (3) would be a z109
  genus certificate (`P+d = 4t`, `u = 1`, root `r/2` of `−t` mod d, `(d,t) = 1`) contradicting MODEL §3 — so no type-2
  triple. This is a second derivation of §16's three-square corollary that uses neither BRAUER nor FIBRES; the two
  derivations agree, which is evidence for the heavier machinery. For ordinary primes both types occur (Dirichlet +
  reciprocity), in agreement with my numerics under pin 10.

**Verdict on pin 11: ACCEPT.** §18 is PROVED relative to z109 MODEL §2 (reviewed in z109) and ordinary geometry of numbers.
It sharpens the open question to: does U (equivalently IE₁, the statement being `∀E₁` once a representation is required to
exist) prove that every prime `≡ 1 (8)` has a three-square representation of type 2? Nothing in the note decides this.

## Pin 10 (`1b133b62d`) — (F), (I) imported from FIBRES; §16 four squareclasses; §17 near powers

**What changed.** (F) and (I) of §14 are no longer hypotheses of the note: they are cited from the director's z110 note
`FIBRES.md` §§1–4 at `58eb75d797083d50430307665a821af18655bf6d` (Theorem part 2 for (F) at ordinary odd q; part 1,
"`Pic(B)/2 = 0` on every 2-cover of `Spec A`", for (I)). New §16: for `x ≡ 2 (4)`, `y ≡ 1 (4)`, `x, y > 0`,
`d = Py²−x² > 0`, the classes `1, −1, 2, −2` are distinct modulo d, and if `(x,y) = 1` then d is not a sum of two squares
over K; in particular every even coordinate of a three-square representation of P is divisible by 4. New §17: `P = x^k+c`
(`k = 2^j ≥ 2`, c ordinary nonzero) forces `1−c` to be an ordinary k-th power.

**Circularity.** FIBRES (its own input list) uses QUAD only at `fb32767b7` §§3–4, 10–11; QUAD §§10–11 do not use §§14–17.
No circularity. ✓

**What I checked in FIBRES (read §§0–4; this is not an audit).** Part 1: `H²_ét(Spec A, 𝔽₂)` is detected at the real
closure (Kummer + Gabber, Merkurjev at `H_P`, pole filling, BRAUER §7); comparison of continuous cohomology of G with étale
cohomology is an isomorphism through degree 2 for finite 2-primary coefficients (dévissage with injectivity in degree 3 on
trivial coefficients, which holds because restriction to the real `C₂` detects `H^{≥2}` of `C₂ * ℤ₂ * ℤ₂`); Shapiro gives
`H²_ét(Y,𝔽₂) = H²(U′,𝔽₂)`, detected on real points of Y, where the Kummer image of `Pic(B)/2` dies. I find this mechanism
sound; it also answers my own earlier objection (W1) that an injection `H²(U) ↪ H²_ét` would not suffice — the argument
proves an isomorphism. Part 2 uses the "functional" of BRAUER §3 and the detected sign; I did not read BRAUER §§3–5 and
have no opinion beyond the statement. FIBRES' own §0 at this SHA still says "independent audit pending"; QUAD cites a
review at `43f6a7dfe`, which I have not seen.

**Verification of QUAD §§16–17 given (F), (I).**
* (I) at `N = 2`: `S₊[Z]/(Z²+P) = S₊[i]` is a 2-cover of `Spec A`, so part 1 applies. ✓
* §16: a root of `−1` mod d gives a root of `−P` modulo `(α)`, `α = x+yv` (multiply by v; `d = −αᾱ`); §15 with `N = 2`,
  `f = J = 1` and `(α)` as the moving ideal (its norm is 2-adically an odd unit) gives `odd(b₊) ≡ e₊ (4)`, but
  `b₊ = x₂+y₂ ≡ 3 (4)` and `e₊ = +1`. ✓ `d ≡ 5 (8)` and the supplements give the other two classes. ✓ Sum of two squares:
  `dw² = g²(a²+b²)`, `d₀ = d/g²`, `−1` square mod `d₀`; `(α, ᾱ) = 1` for coprime x, y (2 and v are units of `S₊`);
  `(α) = (α,d₀)(α,g)²` locally; §15 with `J = (α,g)`. ✓ Three squares: `y = 1`. ✓
* §17: D is the Kurosh factor of the identity double coset in the stabilizer of the root `t = 1`; the character supported
  on it sees exactly one dyadic point and one real point (the positive root, by `χ_t`), vanishes over P; under (F) only the
  Frobenius-fixed identity coset contributes at ordinary q; reciprocity gives `odd(x₂−1) = e∏q^{j_q}`, so `x₂ = b` is an
  ordinary integer with `b^k = 1−c`, `sign(b−1) = e`. ✓

**Reviewer observation on §16 (numerics, scratch `three.py`; ordinary arithmetic only).** Every one of the 556 primes
`p ≡ 1 (8)` below 20000 has a representation `p = o²+e₁²+e₂²` with `e₁ ≡ e₂ ≡ 2 (4)`. So §16 says that an all-squares
prime of a U-model violates a statement that is (apparently) true of every ordinary prime `≡ 1 (8)`; the statement "every
prime `≡ 1 (8)` has such a representation" is `∀E₁`. If it were provable in IE₁, all-squares primes would be excluded in U.
I know of no such proof (the classical three-squares theorem uses Dirichlet's theorem); the note claims none. This is the
sharpest test produced so far and should be stated as such; it is not a decision.

**Verdict on pin 10: ACCEPT (relative).** §§16–17 and the unconditional forms of §§14–15 are PROVED relative to FIBRES
§§1–4 (`58eb75d79`), BRAUER §§1–2,6–7 (`03abc1e43`) and HOLZER §3, none of which I audited. Before any promotion these
z110 inputs need their own accepted reviews at exactly these SHAs.

## Pin 9 (`7d2e2585b`) — §§14–15: the two dyadic branches of norm generators over `A[√P]`

**Changes to §§0, 10–13.** Requests v1 (SHAs and review files of BRAUER/HOLZER named; HOLZER now cited at `5a54c535f` — I
diffed it against `467966872`: §3's statement is unchanged, only clarifications), v2 (§0 Scope now covers §§10–15) and v4
(§§10–15 triaged separately as BARRIER-SCOPED) are applied. Small clarifications in §§10–13 checked (norm of an even-degree
radical; `R[1/2]` maximals; inverse limits; CRT at 2 and P; "odd" ordinary primes in the §13 claim).

**Claims.** `S₊ = A[v]`, `v² = P`; for `α = x+yv` (x, y ∈ R) let `b_± = x₂ ± y₂ ∈ ℤ₂` (2-adic images, `P₂ = 1`) and `e_±`
the two real signs. Hypotheses, used only where stated: (F) each ordinary odd Frobenius is conjugate into the dyadic image
D; (I) squaring is onto on `Pic(S₊[Z]/(Z^N+P))`. Formula (14): if `(α) = fJ^N` with f supported at ordinary odd primes,
then `odd(b_±) ≡ e_± ∏ q^{ord_{q,±} f} (mod 2N)`; for `f = 1` no hypothesis. §15 extends (14) to moving support under (I)
and draws two consequences.

**Verification.**
* `H = ker χ_P = D * τDτ⁻¹ * ⟨τ²⟩` (index-two Kurosh/Schreier in `D * ⟨τ⟩`), and `H = π₁(S₊)^{(2)}` (intersection of the
  two conjugates of a normal subgroup with 2-group quotient is normal in G with 2-group quotient). ✓
* Matching of branches: `χ_v` (v is an `S₊`-unit) vanishes on D because `v ↦ 1` on the chosen dyadic branch, hence on
  `c ∈ D`; complex conjugation fixes `√v` exactly at the positive real place; so D carries the `+` dyadic and the `+` real
  branch. ✓ (Needed, since §11 only placed *a* conjugate of `c₀` in D.)
* `ρ = a∘χ_cyc` on D and 0 on the other two factors is a character of H killed by N; it is the local cyclotomic character
  at the `+` dyadic branch, `a(−1)` on `c`, zero at both `−` branches and on the P-decomposition image `⟨τ²⟩`. ✓
* `C = cores_{L/K}(ρ,α)` extends off `{2, P}` and the primes of f, fills at P (§10), descends to ℚ by BRAUER §7 with
  h = 2∏q; invariants: `a(q)·ord_{q,+}f` at q under (F); `−a(odd b₊)` at 2 (α is a unit over the punctured valuation ring
  because its norm is 2-adically nonzero; units act on `μ_{2^∞}` by the inverse, the uniformizer 2 trivially); `a(e₊)` at
  infinity. I checked the sign conventions against the product formula for `a = q` and `a = −1`. Summing gives (14). ✓
* `f = 1`: no Frobenius enters, so (14) and the unit corollary ("an `S₊`-unit with coordinates in R has both 2-adic
  specializations equal to signed powers of 2, with the real signs") are unconditional relative to §§10–11. ✓
* §15 extension under (I): `I = (d, Z−t)` invertible of norm d; `I = (β)C^N`; `γ = N_{T/S₊}β` is totally positive and its
  two 2-adic values are norms from `ℚ₂(ζ_{2N})` (as `P₂ = 1`), so `odd(γ_±) ≡ 1 (2N)`; apply (14) to `α/γ`. ✓
* Consequence 1: for ordinary `m = x²−Py² ≠ 0` under (F), `b_±` are ordinary signed divisors of m (the ideal lattice between
  `(m)` and `S₊` is ordinary and finite); hence `P = x²+c` forces `1−c` to be an ordinary square. For `m = ±2^j` nothing is
  assumed: `b_±` are signed powers of 2 differing by `2y₂`; with `y = 1` only `(1,−1)`, `(4,2)`, `(−2,−4)` occur, i.e.
  `P = x²+1` or `P = x²−8`. ✓ Independent classical cross-check of one instance: `P = x²+16` is excluded here, and by
  Gauss's criterion 2 is not a biquadratic residue of a prime `a²+b²` with `4 ∥ b`, which is incompatible with all-squares.
* Consequence 2 under (I): `−P ≡ 1 (P+1)` has N-th roots modulo any ordinary power of `P+1` (binomial series, 2
  invertible); with `d = (α)`, `f = 1`: `b_±` are signed powers of 2; the stated special cases follow (the norm is odd). ✓

**Verdict on pin 9: ACCEPT.** The unconditional statements of §§14–15 are PROVED relative to §§10–11 and therefore relative
to z110 BRAUER §§1–2,6–7 (`03abc1e43`), which I have not audited; the remaining statements are correctly marked CONDITIONAL
on (F) and/or (I). None of this is a contradiction with the all-squares hypothesis, and none bears on ES.

## Pin 8 (`fb32767b7`) — §§10–13: the pro-2 group away from 2 and P under the all-squares hypothesis

**Claims.** For an all-squares odd prime P of R ⊨ U, `A = R[1/(2P)]`: (§§10–11) the maximal pro-2 quotient G of the étale
fundamental group of `Spec A` is the free pro-2 product `⟨c⟩ * ⟨x⟩ * ⟨τ⟩ ≅ C₂ * ℤ₂ * ℤ₂`; the image of `G_{ℚ₂}` is
`⟨c,x⟩` and equals the image of dyadic inertia. (§12) Squaring is surjective on `Pic R[√−P]`. (§13) The induced
`ℤ₂`-tower over `A[√−P]` splits completely at 2, at P and at every ordinary prime; at a nonstandard split prime q a
non-split fibre yields a Brauer class of K ramified at q alone. No contradiction and no decision is claimed.

**Dependencies outside this note.** z110 `BRAUER.md` §§1–2 (Br of Bézout localizations injects into Br(K); local-to-global
gluing), §6 (idempotent separation), §7 (classes extending over all local rings of `R[1/h]`, h ordinary, extend globally and
descend to ℚ), at `03abc1e43`; z110 `HOLZER.md` §3 (Legendre's ternary criterion in U with supplied roots) at `467966872`.
I read these sections and checked that the statements are used within their hypotheses (L = ℚ, h ∈ {2, q}; pairwise
coprime positive `1, P, n` with the three roots supplied). I did **not** audit their proofs; they have their own review
files. For HOLZER §3 I did check the core mechanism (the congruence lattice gives an integral symmetric ternary form of
determinant −1, which is isotropic after the z109 reduction to an ordinary unimodular form).

**Verification of the new arguments.**
* §10: `V = R_{(p)}` is a valuation ring with principal maximal ideal; `J = ⋂ p^jV` is prime, `D = V/J` a DVR,
  `W = V[1/p]` local with residue field `Frac D`, V the preimage of D. `H_p = ℚ_p` for ordinary p; `H_P ≅ k((t))` with k
  quadratically closed of characteristic 0, so its maximal pro-2 Galois group is `ℤ₂`, all inertia. "Filling a pole"
  (approximate matrix units over `Frac D`, lift a basis to W, structure constants and the Azumaya determinant lie in V):
  correct. `Br(M/H_P) = 0` for cyclic 2-power M. ✓
* §11: `H¹(G,𝔽₂) = A^×/A^{×2} = ⟨−1, 2, P⟩` (units of A are `±2^iP^j`; checked independently before the pin);
  `c₀, x, τ` form the dual basis (`P ≡ 1 (8)`; `−1, 2` squares in `H_P`). Detection of `H²(G,𝔽₂)` on `⟨c₀⟩`: the crossed
  product is Azumaya over A, splits over the real closure, fills at P, hence by BRAUER §7 (h = 2) is rational with all odd
  and the real invariant zero, hence zero; a split crossed product solves the central `μ₂` embedding problem (Pic A = 0).
  Induction over central extensions gives the universal property of `C₂ * ℤ₂ * ℤ₂`. ✓ Dyadic image: Kurosh for open
  subgroups; `χ₂ ∪ ψ = 0` on H; `(2,5)₂ = −1` bounds the rank by 2; `(−1,−1)₂ = −1` and compactness give a conjugate of
  `c₀` in H; inertia is onto. ✓
* §12: normality of `R[√−P]` at 2 (uses `P ≡ 1 (4)`) and at P; reduction of a class to an ideal with basis
  `(n,0), (z,1)`, `(n,2P) = 1`, `z² ≡ −P (n)`; HOLZER §3 gives `n = N(α)`; `L = I/(α)`, `J = B+L`, `LJ̄ = J`, so
  `[I] = [J]²`. ✓ (Consistency: this forces such n to be `≡ 1 (4)`, in agreement with §4 at ordinary primes.)
* §13: the sign is `χ_{−P}`; the 2-adic and P-adic decomposition images are single reflections; for split q the class
  `cores_{E/K}(χ,β)` with `λ = (β)J^m` extends off `{2, P, q}`, fills at 2 and P, splits at infinity, and has residue χ on
  the λ-fibre at q; for ordinary split q, BRAUER §7 over `R[1/q]` and reciprocity kill it; ordinary inert q gives a
  reflection. ✓

**Requests.** v1: in §0 name the BRAUER/HOLZER SHAs and their review reports instead of the bare word "reviewed" (the
director's own 20:28/20:38 notes called them "under review"); v2: mention §§10–13 in §0 Scope ("structural consequences of
the all-squares hypothesis; no nonstandard prime is controlled; no decision"); v3: optional corollary; v4: triage §§10–13
separately from the §§2–9 RECORD candidate (a consequence of a hypothesis that may be inconsistent is not a record by
itself).

**Verdict on pin 8: ACCEPT (relative labels as stated above).**

## Pin 7 (`6b4eaf5c7`) — citation fix

Diff from pin 6: §0 review line (both reports through §9 at `20d55a6db`), "Recall that `Ê(ℚ) = {±1}`" in §6, and the §8
prime input now takes `q = 2N·∏_{3≤p≤√log N} p` as the modulus in Chang's Corollary 11, with the bare power of two no
longer used. Checked: `ℓ ≡ −1 (q)` ⇒ `ℓ ≡ −1 (2N)`; `q = N^{1+o(1)}`; `max_{p|q} log p = o(log q)`;
`log rad(q) ≍ √log N` so Theorem 10's printed `log log rad(q)` is positive and large; `ℓ < q^{12/5+o(1)} ≤ N^{49/20}` for
large N; `ℓ ≥ 2N−1` exceeds the fixed support bound. c1 is resolved. Extra reviewer numerics for the widened §7
(scratch `stepanov2.py`, exhaustive over w): all primes `ℓ ≡ −1 (2N)`, `ℓ ≤ N^{2.45}`, for N = 8, 16, 32, 64
(4, 8, 17, 43 primes) have no admissible w — consistent, far below the proved threshold.

**Verdict on pin 7: ACCEPT, no open requests.** Final labels as under pins 5–6.

## Pins 5–6 (`53a3179a4`, `20d55a6db`) — relabel, wider Stepanov range, GRH removed

* **Pin 5** changes §0 only. Checked: the split "§§2–7 and the §9 window implication need no prime-distribution input; §8
  and the §9 nonstandard prime do" is accurate; second report pointer added (I have not read `REVIEW_QUAD2.md`; my verdicts
  on pins 1–6 were formed independently of it).
* **Pin 6, §7 (restated).** For all large `N = 2^r` and **every** prime `ℓ ≡ −1 (2N)` with `ℓ ≤ N^{49/20}`: for every
  `w ∈ 𝔽_ℓ^×` some root x of `X^N = w` has `1−x` zero or of even order. Re-derived every inequality for the new range with
  `M = (ℓ+1)/N`:
  * `M < N/3`: `f(u) ∈ μ_M` for N distinct u, while each fibre of `f(X) = (X−v)/(X(1−vX))` has at most two points
    (`cvX² + (1−c)X − v` is not identically zero as `v ≠ 0`); so `N ≤ 2M < 2N/3`, impossible. ✓
  * `N/3 ≤ M ≤ 2N^{29/20}`: with `A = D = ⌊√N⌋`, `B = ⌊D/5⌋`, `C = ⌊DN/(10M)⌋ ≫ N^{1/20}`: `ABC > D(A+D)` (needs
    `BC > 2D`, true once `C ≥ 11`); `AB ≤ N/5 < N/3 ≤ M`; `A < N`; `A+BN ≤ √N + N^{3/2}/5 < N²/3 − 1 ≤ ℓ`; `D < ℓ`;
    degree `≤ A + BN + 2CM ≤ A + 2DN/5 < DN`. The rest of the Stepanov argument is unchanged from pin 2 (checked there). ✓
    ("Sufficiently large" is roughly `N ≳ 2^{160}`; no effective onset is claimed or needed.)
* **Pin 6, §8 prime input.** Local source `sources/lit2026/chang-short-character-sums-composite-moduli.txt` read at the cited
  lines: Corollary 11 states "Assume q satisfies that log p = o(log q) for any p|q. If (a,q)=1, then there is a prime
  P ≡ a (mod q) such that P < q^{12/5+o(1)}" — quoted accurately; the earlier internal audit
  (`reviews/pointwise-size-step1-review.md` §C) confirms Siegel zeros are handled inside the corollary. With `a ≡ −1` this
  gives `ℓ ≡ −1 (2N)`, `ℓ < N^{12/5+o(1)} ≤ N^{49/20}`; `ℓ ≥ 2N−1 > M` (the fixed support bound) for large N. ✓
  **c1 (SHOULD-FIX, citation hygiene).** For the bare modulus `q = 2N = 2^{r+1}` the radical is `q' = 2` and the middle
  term of Chang's Theorem 10, `log log q' / (log q' · log 2K)`, is **negative**, so the corollary's own proof (which goes
  through Theorem 10) is degenerate exactly there, although the corollary's literal hypothesis is satisfied. The note's
  "padded alternative" — modulus `2N·∏_{3≤p≤√log N} p = N^{1+o(1)}`, residue `≡ −1` — has `log q' ≍ √log N → ∞`,
  `θ log q ≫ (log N)^{1/10}`, and sits well inside the regime the earlier audit called safe. Make the **padded modulus
  the primary citation** and demote `q = 2N` to a remark (or cite the classical prime-power-modulus results for it, marked
  as recalled/unverified offline). This affects wording only: with the padded modulus the input is exactly a quoted theorem.
* §9 is unchanged in text; its "window of §7" is now the wider range, and its nonstandard-prime corollary inherits Chang
  instead of GRH. Checked that both statements remain correct under the new §7.

**Verdict on pins 5–6: ACCEPT** (c1 to be folded into the next pin). Labels: §§2–7 and the §9 power-class test PROVED rel.
z79 Bézout, z84 LLL and ordinary algebraic number theory / class field theory; §8 and the §9 nonstandard prime PROVED rel.
additionally z83 §10 (U only; not needed in IE₁), Chang Cor. 11 and (for the prime) Wilmers as reported by D'Aquino. No
GRH, no Leopoldt. Scope caveats as in pin 3: nothing here decides ES, `IE₁ ⊢ ES`, or the existence of nonresidues at every
odd prime; priority unchecked.

## Pin 4 (`bc10ec3a3`) — §9 and clarifications

* Clarifications t1 (IE₁ needs no conservation), t3 (tower-lemma statement, `r = 0` conventions), t4 (scope of the scheme)
  are applied as requested; checked.
* **§9 Nonstandard prime (claimed PROVED rel. also Wilmers).** In a model of **IE₁**, an all-squares odd prime P has a
  nonstandard prime divisor of `P−1`. Verified: if all prime divisors of `P−1` were ordinary, take H nonstandard in a
  nonstandard PA initial segment C (Wilmers, JSL 1985, as reported in D'Aquino 1997 — local text
  `data/z66/ie1/dAquino1997_NDJFL_tennenbaum_fulltext.md` line 286: "any nonstandard model of IE₁ has a nonstandard initial
  segment which is a model of PA"; original not consulted). `D = gcd(P−1, H!) ≤ H!` lies in C; divisors of elements of C lie
  in C, so primes of C are primes of the model and conversely for divisors of D; the largest prime divisor of D in C is a
  prime divisor of `P−1`, hence ordinary; so all prime divisors of `P−1` (each divides D) are below an ordinary bound.
  With M their product, §8 gives `d > 1`, `d | P−1`, `(d,M) = 1`; its least divisor `> 1` (IE₁ leastness) is a prime divisor
  of `P−1` outside the set. Contradiction. ✓ Depends on §8, hence on GRH.
* **§9 Power-class version (claimed PROVED with §§4–7; no progression theorem).** If `P−1 = a_rs_r^{2^r}` with ordinary `a_r`
  for every ordinary r (no common support), then every prime ℓ in the §7 window for large `N = 2^r` divides `P−1`.
  Verified: normalization of exponents below N; `s_r` infinite and `2^∞`-divisible; `ρ = s_r/s_{r+1}²` rational with
  `v_q(ρ) ∈ {0,1}`; irreducibility, balance, norm coherence and the tower lemma as in §8; `ℓ ∤ P−1` ⇒ `ℓ ∤ a_r`, roots
  distinct, contradiction with §7. ✓ The note correctly says this does not exclude `P ≡ 1` modulo every ordinary h.

**Verdict on pin 4: ACCEPT.** Same scope caveats as pin 3.

## Pin 3 (`b7ef80100`) — what is new

* **§6 Tower lemma (ordinary number fields; replaces the (L₂) hypothesis).** `F₀ = ℚ`, `F_r = ℚ(A_r)`, `[F_r:ℚ] = 2^r`,
  `A_r^{2^r} ∈ ℚ^×`, `A_{r+1}² = t_rA_r`, `t_r ∈ ℚ^×`. If `η_r ∈ Ê(F_r)` (pro-2 completed units) are norm compatible and each
  is trivial at all dyadic places, then all `η_r = 1`. **Consequence:** norm-coherent balanced `α_r` of norm P (all-squares),
  dyadically 1, have odd order modulo every ordinary h.
* **§8 Theorem (now without Leopoldt).** At an all-squares odd prime P of a U-model, for each ordinary M>0 there is a divisor
  `d > 1` of `P−1` with `(d,M) = 1`. Hence in a split `P = 1+ab`, a odd, b dyadic, both a and b are infinite.
  Label claimed: PROVED rel. §0 inputs including ordinary Dirichlet GRH.

## Pin 3 — verification

**Independence.** From the 20:47 one-paragraph `QUAD.live` sketch I reconstructed the Leopoldt-removal on my own before the
pin was read, in the equivalent T-adic form (limit cocycle `d: G_ℚ → ℤ₂[[T]](1)` with the affine action, graded pieces
`ℤ₂(m+1)`, dévissage at the level of cocycles normalized to vanish on `D₂`). The pinned §6 is the same argument written with
moments `c_m(g) = ∫ i^m dμ_g`. I then checked the pinned text line by line.

* *Matching unit.* For each h, §5 gives `α^t ≡ u (h)`, t odd; in the finite 2-group `(O_F/h)^×{2}` the odd exponent can be
  inverted, so α is matched by a unit; closed nonempty nested conditions on the compact group `Ê(F)` give η. `α ≡ 1 (2^j)`
  for all j ⇒ η trivial in the pro-2 completion of `∏_{v|2} O_v^×`. ✓
* *Kummer cocycle.* Coordinates `g(u_{g⁻¹τ,j})/u_{τ,j}`; verified the cocycle identity for the module `M_r = ℤ₂(1)[X_r]`;
  coherent roots in j; a coboundary yields equivariant roots, hence a `2^j`-th root in `F_r` (stabilizer of the inclusion), so
  the class detects η_r. ✓
* *Normalization on `D₂`.* `ε_j` is a local `2^j`-th power at each dyadic completion (odd torsion is 2-divisible), so the
  restriction to `D₂` is a coboundary at every level; compactness; uniqueness from `M_r^{D₂} = 0` (an open subgroup of `D₂`
  fixing an embedding still has infinite cyclotomic image). Uniqueness gives exact norm compatibility; `d₀ = 0` because
  `Ê(ℚ) = {±1}` injects 2-adically. ✓
* *Affine action.* `X_r ≅ ℤ/2^r` via `A_r ↦ ζ^iA_r` needs exactly `[F_r:ℚ] = 2^r`; restriction is reduction of i;
  `κ_{r+1} ≡ κ_r (2^r)` from `A_{r+1}² = t_rA_r`; action `i ↦ κ(g)+χ(g)i` with the extra χ from the twist. ✓
* *First nonzero moment.* With lower moments identically zero, `c_m(gh) = c_m(g)+χ(g)^{m+1}c_m(h)` (binomial expansion);
  `c_m|D₂ = 0`; all moments zero ⇒ measure zero (Mahler / the note's Lucas argument); `m ≥ 1`. ✓
* *Odd inertia.* `c_m|I_ℓ` is a homomorphism to ℤ₂ (χ unramified), factors through tame inertia; conjugating by Frobenius:
  the cocycle identity gives the factor `ℓ^{m+1}`, the tame relation gives ℓ; `m ≥ 1` and torsion-freeness ⇒ 0. ✓
* *Global step.* `ρ = (c_m, χ^{m+1}) : G_ℚ → ℤ₂ ⋊ ℤ₂^×` is a homomorphism with pro-2 image, trivial on all odd inertia
  groups. If `ρ(D₂) ≠ ρ(G_ℚ)`, a finite quotient yields an index-2 subgroup containing the image of `D₂`, i.e. a quadratic
  field unramified at all odd primes in which 2 splits; the only quadratic fields unramified at odd primes are
  `ℚ(i), ℚ(√2), ℚ(√−2)`, all ramified at 2. So `ρ(G_ℚ) = ρ(D₂)` and `c_m ≡ 0`. ✓ (This is the classical fact that the
  decomposition group at 2 is all of `Gal(ℚ_{\{2,∞\}}(2)/ℚ)`.)
* *Consequence.* The sets of matching units are compact, nonempty and mapped into each other by norms (norm commutes with
  reduction mod h and `N(α_{r+1}) = α_r`); a coherent choice exists; the tower lemma kills it. ✓
* *§8.* The decomposition `b = a_r s^N`, `a_r` supported in `S₀` with exponents `< N`, as an `∀E₁` alternative search:
  IE₁ proof by least t in `b = s^Nt` (exact powers of each `q ∈ S₀` in t are `< N`; the remaining cofactor is a divisor
  coprime to M, hence 1); transferred to U by z83 §10. `s_r` infinite and divisible by every ordinary power of 2 (§4).
  `ρ = s_r/s_{r+1}²` satisfies `ρ^N = a_{r+1}/a_r ∈ ℚ`, so `ρ ∈ ℚ` by §2 (K ∩ Q̄ = ℚ); the exponent ranges force
  `v_q(ρ) ∈ {0,1}`, so `t_r = ρ` is an ordinary positive integer, `a_{r+1} = a_rt_r^N`. Irreducibility of `X^N + a_r` from
  primality of P; `A_{r+1}² = t_rA_r` consistent with `A_{r+1}^{2N} = −a_{r+1}`; `α_r = 1−A_rs_r`: norm P, balanced,
  dyadically 1, `N_{F_{r+1}/F_r}(α_{r+1}) = 1−t_rA_rs_{r+1}² = α_r`. For large N and ℓ from §7, `ℓ > M`: `ℓ ∤ P−1`, the N
  roots y of `X^N = −a_r` mod ℓ are distinct, `ys̄_r` runs over the roots of `X^N = 1−P ≠ 0`, all `1−ys̄_r` of odd order:
  contradiction with §7. Smith corollary with `M = 2a`. ✓

**Dependencies, as verified or not.**
* Re-read and checked: z84 §4 (LLL as a rule-on-theorems loop at each ordinary rank), z79 §4 (Bézout in U by a
  parameter-free loop). Not re-derived: z83 §10 (bounded-existential conservation) — used **only** for the decomposition
  search in §8. For models of IE₁ (Smith's setting) it is not needed: the decomposition is proved in IE₁ directly and
  `IE₁ ⊇ U`.
* Ordinary inputs taken as classical: Dedekind ideal theory, Artin reciprocity for ray class fields, Kummer theory, tame
  inertia relation, Dirichlet unit theorem, Mahler-type density of polynomials. Dirichlet GRH (campaign status: external
  Lean check reported, unrefereed) is used for one ordinary prime `ℓ ≡ −1 (2N)` in `[N^{9/4}, 2N^{9/4}]`.

## Pin 3 — attempted falsifications

* Cyclotomic sub-case of the tower lemma (`A_r = ζ_{2^{r+1}}`, `t_r = 1`, `κ = (χ−1)/2`): the lemma then follows from the
  known Leopoldt theorem for abelian fields — consistent; the cyclotomic units are norm-coherent but dyadically nontrivial.
* Looked for a gap where the unit property is needed but not available: it is needed only for the zeroth moment, where the
  note uses `d₀ = 0` instead; for `m ≥ 1` every continuous cocycle into `ℤ₂(m+1)` is automatically unramified at odd primes.
* Looked for hidden use of a Galois or cyclotomic tower: none; only `[F_r:ℚ] = 2^r` and `A_r^{2^r} ∈ ℚ^×`.
* Consistency with reviewer numerics C1 (§4-only coverings kill each tested ordinary a) and with the N = 2, 4 enumeration
  (s2): no conflict.
* Could not test the nonstandard statement numerically; the whole argument is semantic plus ordinary number theory.

## Pin 3 — remarks (none blocking)

* t1 Record that the IE₁ form needs no conservation (above).
* t2 (= s1) GRH looks removable via an unconditional prime number theorem for moduli `2^r` with level exponent above 1/3
  (recalled from the literature, **unverified offline**) after restating §7 for a window `ℓ ≤ N^{3−δ}`; otherwise every
  summary line must keep "rel. Dirichlet GRH" (§0 does).
* t3 Statement hygiene in the tower lemma (`Ê(ℚ) = {±1}`; the meaning of dyadic triviality) and the `r = 0` conventions in §8.
* t4 Exports: the result is a scheme over ordinary M; the all-squares hypothesis is used semantically and nothing is claimed
  about the existence of such P; Smith p. 430 "as read from the local OCR; later literature unchecked; no priority claim".
* s2 of pin 2 is subsumed for finite support; it remains only as a GRH-free finite certificate for small cases.

## Verdict on pin 3

**ACCEPT.** I found no gap in §§1–8. Label "PROVED rel. the §0 inputs, including ordinary Dirichlet GRH" is justified as
scoped: for each ordinary M, in every model of U an all-squares odd prime P has a divisor `d > 1` of `P−1` coprime to M;
with a dyadic split `P = 1+ab` both factors are infinite. This is a necessary condition on hypothetical all-squares
U-models. It is **not** a proof that every odd prime has a nonresidue in U or IE₁, **not** an ES statement and **not** a
decision of `IE₁ ⊢ ES`. One cross-lab review by a single reviewer of a long chain (LLL transfer → ray descent → tower
lemma → Stepanov); a second independent review is advisable before any STATUS promotion as a record, and priority has not
been (and could not be) checked offline.

## Pin 2 (`f49d22ee5`) — what is new

* §§0–4: fixes m1–m5 of pin 1 applied (checked each); a "sign variant" of §2 for general F (not used later).
* **§5 Ray lemma (PROVED claim).** P an all-squares odd prime of R ⊨ U, F ordinary totally imaginary of degree d, `A = O_F`,
  `α ∈ A⊗R`, `N(α) = P`, `|σ(α)| ≍ P^{1/d}` at all embeddings. Then for every ordinary h≥2 the image of α in
  `(A/hA)^× / image(A^×)` has odd order (ordinary units only).
* **§6 (CONDITIONAL on (L₂) = Leopoldt at 2 for F).** If moreover `α ≡ 1 (2^j)` for all ordinary j, α has odd order in
  `(A/ℓA)^×` for every ordinary odd prime ℓ.
* **§7 (PROVED claim, finite fields).** For large `N = 2^r` and a prime `ℓ ≡ −1 (2N)`, `N^{9/4} ≤ ℓ ≤ 2N^{9/4}`: for every
  `w ∈ 𝔽_ℓ^×` some root x of `X^N = w` in `𝔽_{ℓ²}` has `1−x` zero or of even order (Stepanov).
* **§8 (CONDITIONAL on (L₂) for the pure fields `ℚ((−a2^e)^{1/N})`; rel. §5 and Dirichlet GRH).** In a U-model, an
  all-squares odd prime `P = 1+ab` with a odd, b dyadic, has both a and b infinite (b: unconditional, §4).

## Pin 2 — verification (line by line; independent numerics where possible)

* *§2 sign variant.* Existence of an ordinary integral intertwiner C with `sgn det C = sgn det B` by transfer from the real
  closure of K to ℝ and rational approximation of an open condition; `B' + htC` keeps equations and congruence. ✓
* *§5.* (i) `S/αS = k`: cokernel killed by P (adjugate); rank `d−1` (two independent null rows would force `P² | P·det`). ✓
  (ii) `A ↪ k`: an ordinary nonzero element of αS would have norm a nonzero multiple of P. ✓ (iii) L = 2-part of the ray
  class field mod h embeds in k compatibly (k quadratically closed); §2 applies to `E = O_L` (rank de, ordinary). ✓
  (iv) (5.1) `Σ_I S·d_I = α(D⊗R)`: checked the localization argument on the non-Noetherian ring S (T = E⊗_A S projective of
  rank e; equality of submodules of `F⊗K` is local; at 𝔪 ∋ α the kernel of a surjection `T_𝔪 → S_𝔪/α` is a free module with
  one coordinate scaled by α). ✓ (v) `c_I = d_I/α ∈ D⊗R` has all archimedean absolute values bounded (`|σ d_I| ≪ P^{1/d}`
  from the balanced basis, `|σ α| ≫ P^{1/d}`), hence ordinary; the `c_I` generate D because `(D/D₀)⊗R = 0` forces
  `D/D₀ = 0`. ✓ (vi) `B' = λB` ⇒ `d'_I = N_{L/F}(λ)d_I = βc_I`, `β ∈ F`; `det(J') = βD` ⇒ `N_{L/F}(J') = (β)`, `β ∈ A`;
  `β ≡ α (hS)` by multilinearity and invertibility of D. ✓ (vii) Artin reciprocity (ordinary): norms from L are trivial in
  `Gal(L/F) = Cl_h(F){2}`, so (β) has odd order in the ray class group; `α^t ≡ u (hS)`, t odd, `u ∈ A^×`. ✓
  Only the lower bound in the balance hypothesis is used. My earlier objection O2 ("transfer to α unproved; units of S") is
  answered: the proof never meets units of `A⊗R`. Sanity in ℕ: the statement is the classical "𝔭 = (α) splits completely in
  the 2-part of the ray class field ⇒ α has odd order modulo units mod h".
* *§6.* (L₂) is equivalent to Leopoldt's conjecture at 2 for F (rank form; 2-power roots of unity inject). The compactness
  argument is correct (replace `u_j` by `u_j^{t'}`, `tt' ≡ 1` modulo the exponent of the finite 2-group). ✓
* *§7.* Checked: the N roots are `vu`, `u^N = ε`, all in the norm-one group; `f(u) = (1−vu)^{ℓ−1} = (u−v)/(u(1−vu))`,
  `f(u)^M = 1`; case `v = 1` (the case `v = −1` cannot occur); every parameter inequality for large N (they hold for
  `N ≳ 2^{32}`; with the natural bound `(C−1)M` in the degree count); `Δ^t` multiplies each monomial by a polynomial of
  degree ≤ 2t; `D(A+D)` linear conditions against ABC unknowns; order ≥ D at each u because the multiplier
  `u(u−v)(1−vu) ≠ 0` and `D < ℓ`; non-vanishing by the valuation at v (Vandermonde in exponents distinct mod ℓ, simple
  zero of f at v as `v² ≠ 1`, `AB ≤ M`). ✓
  *Independent numerics* (reviewer scratch `stepanov.py`, exhaustive over all `w ∈ 𝔽_ℓ^×`, arithmetic in `𝔽_ℓ[i]`): no
  admissible w for N = 8, 16, 32, 64 at each of 47 primes `ℓ ≡ −1 (2N)` in or near the window (e.g. N=64: 12 primes in
  `[11903, 19583]`); N = 2, 4 do have admissible w at some ℓ, as the "sufficiently large N" clause requires.
* *§8.* `b = 2^e s^N` as an `∀E₁` alternative search (IE₁ least `t` in `b = s^N t`, then z83 §10 conservation); s infinite and
  dyadic; irreducibility of `X^N + a2^e` from primality of P via the reciprocal factorization; `α = 1−As`,
  `N(α) = 1 + a2^e s^N = P`, balanced since all conjugates of A have the same ordinary modulus, `α ≡ 1 (2^j)`; lying-over maps
  `A ↦ y` for each root y of `X^N = −a2^e` in `𝔽̄_ℓ`; `ys̄` runs over all roots of `X^N = −ab ≠ 0`. Contradiction with §7. ✓
  The GRH input is used only for the existence of one ordinary prime ℓ in the window.

**Status of the hypothesis.** (L₂) for `ℚ((−a2^e)^{1/N})`, N large, is a genuinely open instance of Leopoldt's conjecture
(the Galois closure is a non-abelian Kummer extension of a cyclotomic field; unit rank `N/2−1`). The note does not claim
it and says the December 2026 announcements are not a verification. CONDITIONAL is the right label.

## Pin 2 — attempted falsifications / stress tests

* **C1 (ordinary-modulus covering; reviewer scratch `cover.py`; numerics only).** Using only §4 and the IE₁/∀E₁ fact
  "b dyadic ⇒ b mod M ∈ ⟨2⟩ mod M" one gets κ ∈ Ẑ with `1 + a·2^κ` of odd order modulo every odd `p ∤ a`. With
  `F₀ = 3·5·17·257·65537 | a` forced, a finite covering search (κ mod 720720, primes ≤ 10⁶ with `ord_p(2) | N`) leaves no κ
  for `a = F₀a'`, `a' ∈ {3,5,…,35, 641, 6700417}` (≤ 13 primes ≤ 71 suffice); for `a = 2^{32}−1` the unique survivor κ ≡ 0
  dies at `641 | F_5`; for `a = 2^{64}−1` κ ≡ 0 survives modulo 2882880 (it dies only at factors of `F_6`). So §8's
  conclusion is consistent with, and for each tested a already implied by, §4 — no contradiction with the pin.
* Tried to make §5 fail through units of `A⊗R`, non-principal D, h not coprime to disc(L): none applies (β is ordinary by
  construction; D only needs invertibility; J' is coprime to h).
* Tried small N in §7: fails as expected; the lemma is only claimed for large N.

## Pin 2 — suggestions (none blocks the labels)

* s1 (SHOULD, dependency) The GRH input looks removable: the Stepanov inequalities have slack for any `ℓ ≡ −1 (2N)` with
  `N^{1+δ} ≤ ℓ ≤ N^{3−δ}`, and unconditional Linnik-type exponents below 3 for moduli `2^r` exist in the literature as far
  as I recall (not checkable offline — treat as unverified). If adopted, §7 must be restated for a range of ℓ; otherwise keep
  GRH and say in §0 that it is used only to find one ordinary ℓ.
* s2 (**reviewer-originated observation; not part of the verdict; not checked by anyone else**) (L₂) is a theorem when the
  unit rank is ≤ 1, i.e. for N = 2 and N = 4. Then §§5–6 are unconditional there, and for small ℓ the conclusion of §7 can
  be certified by finite enumeration: scratch `forced.py` finds no admissible `w ∈ 𝔽_ℓ^×` for N = 4 at
  ℓ ∈ {3, 7, 11, 19, 23, 31, 43, 47, 71, 79, 103, 127, 191, 223, 383} (ℓ ≡ 3 (4), ℓ < 400). If the author adopts and
  proves this, the unconditional corollary is: for ordinary a, each of these ℓ divides a. It is not uniform in a and does
  not replace §8. Needs an independent check before any export.
* s3 (§0 wording) STATUS delta should name the hypothesis: "Leopoldt's conjecture at 2 for the pure fields
  `ℚ((−a2^e)^{1/N})` (open)", and say "for the dyadic split `P = 1+ab`".
* s4 (§8, cosmetic) say that the N roots y are distinct because `ℓ ∤ N·a·2^e`.

## Verdict on pin 2

**ACCEPT.** §§1–5 and §7: PROVED relative to z79 Bézout, z84 fixed-rank LLL, z83 §10 conservation (for the `b = 2^e s^N`
search in §8 only) and ordinary algebraic number theory / class field theory. §§6, 8: CONDITIONAL on (L₂) for the named
pure fields and relative to Dirichlet GRH — correctly labelled. Scope: a statement about all-squares primes of the special
form `1 + a·b` with b dyadic; **no** bearing on ES, on `IE₁ ⊢ ES`, or on nonresidue existence at general primes. One
cross-lab review; not externally refereed; no priority claim (Smith's p. 430 question as read from the local OCR; later
literature unchecked).

## Pin 1 — what is claimed

* **§2 Lemma.** R ⊨ U (signed, discretely ordered), A a fixed ordinary order of rank d in a totally imaginary number field F,
  n>0, a unital homomorphism A → R/nR. Then for each ordinary h≥2 coprime to n there is a nonzero ordinary ideal J ⊆ A with
  `|A/J| ≡ n (h)`.
* **§3 Theorem.** For each fixed ordinary m≥3, U proves: `n>0, (m,n)=1, n | Φ_m(z) ⇒ n≡1 (m)`. Hence for fixed ordinary r≥1,
  `x^{2^r} ≡ −1 (n)`, n odd ⇒ `n≡1 (2^{r+1})` in U, IE₁⁻, IE₁, IΔ₀ (Smith NDJFL 1993 Q5.3 as read locally; p. 430).
* **§4 Corollary.** In a U-model, an odd prime P at which every unit is a square is infinite and `P mod m` has odd order in
  `(ℤ/m)^×` for every ordinary m≥2.
* Not claimed: ES, IE₁-provability of ES either way, nonresidue existence, any statement with varying m, priority.

## Pin 1 — verification (independent, mathematical; no same-engine dependence)

I reconstructed a proof of the §3 theorem **blind**, from the 20:06 `QUAD.live` one-paragraph outline only, before reading
the pin or the earlier reviewer comments; my reconstruction agreed with the pinned route. I then read §§1–4 line by line
trying to break each step. Step ledger (all ✓ unless noted):

1. *K ∩ Q̄ = ℚ for K = Frac(R).* Bézout (in U: `notes/z79/IE1_BASE.md` §4 proves it by a parameter-free loop whose base and
   step are IOpen theorems, so the theorem rule applies; I re-read that proof) ⇒ GCD domain ⇒ integrally closed. An element
   algebraic over ℚ has an ordinary multiple integral over ℤ, hence in R; the Cauchy root bound holds in any ordered
   field; an element of a discretely ordered ring bounded by an ordinary integer is ordinary. ✓
2. *Ordinary irreducibles stay irreducible over K; K⊗F is a field.* Coefficients of a monic K-factor are symmetric functions
   of roots algebraic over ℚ, so lie in K ∩ Q̄ = ℚ. ✓
3. *Norm positivity.* The real closure of K contains ℝ ∩ Q̄; a defining polynomial with no real root splits there into d/2
   definite quadratics; the norm is a product of sums of two squares and is nonzero on a field. ✓ (Only place "totally
   imaginary" is used.)
4. *Lattice.* With an integral basis starting with 1, the kernel L of `R⊗A → R/nR` has the displayed basis `B₀`, `det B₀ = n`;
   L is an ideal, so multiplication by a ∈ L factors as `B₀Y`, Y over R; `N(a) = n·det Y`, `det Y ∈ R` positive hence ≥ 1.
   `N(a) ≤ C‖a‖^d` because N is a fixed integral form of degree d. ✓
5. *LLL in U at fixed rank d* (`notes/z84/IE1_ALGO.md` §4). I re-checked that this is a legitimate use of the rule on
   theorems: state "size-reduced `B₀U`, terminal or `∏D_i ≤ M − s`", bound on U from `h_i² = D_i/D_{i−1} ≤ M` and Cramer
   (depends only on the input), integer drop of the potential at a failed Lovász test. Base and step are universally closed
   theorems; nothing in them depends on d being 4. The determinant n may be nonstandard; only the **rank** must be ordinary. ✓
6. *Balance.* `g₁ = ‖b₁‖ ≥ (n/C)^{1/d}`, `g_{i+1}² ≥ g_i²/2`, `∏g_i = n` ⇒ every `g_i`, hence (size reduction) every column,
   is `≍ n^{1/d}` with ordinary constants. Inequalities are polynomial after raising to the d-th power, valid in the real
   closure. ✓
7. *S_j ordinary.* `S_j = B⁻¹T_jB`; cofactors of B are `≤ ∏` of d−1 column lengths (Hadamard) `= O(n^{(d−1)/d})`, `det B = ±n`,
   entries of `T_jB` are `O(n^{1/d})`. So entries of `S_j` are elements of R bounded by an ordinary integer. ✓
8. *Lift.* The solution set of the ordinary integer system `T_jX = XS_j` over a torsion-free ring is the R-span of an
   ordinary ℤ-basis of integer solutions (Smith normal form; the kernel is pure). `R/hR = ℤ/h` by division. So B' ordinary,
   `B' ≡ B (h)`, `det B' ≡ ±n (h)` is a unit mod h, so `det B' ≠ 0`. ✓
9. *Sign.* `B'B⁻¹` commutes with all `T_j`, hence is multiplication by a nonzero element of `K⊗F`, with positive determinant
   by step 3. So `|det B'| ≡ n (h)`. `J = B'ℤ^d` is `T_j`-stable, i.e. an ideal, of index `|det B'|`. ✓
10. *§3.* `∏_{j=1}^{m−1}(1−ζ^j) = m`, m invertible in A/J ⇒ ⟨ζ⟩ acts freely off 0 ⇒ `|A/J| ≡ 1 (m)`. The universal sentence is
    true in every model of U, hence provable. Dyadic specialization `m = 2^{r+1}`, r≥1. ✓
11. *§4.* All units square ⇒ `k = R/P` quadratically closed of characteristic 0 (P infinite: ordinary odd primes have
    nonsquares). H = odd part of `(ℤ/m)^×`; `F = ℚ(ζ_m)^H` is an abelian 2-extension (quadratic tower, embeds in k) and
    totally imaginary (−1 ∉ H, Galois). A = `ℤ[ζ_m]^H`, h = m, (P,m)=1. Each composition factor `A/𝔭 = 𝔽_Q`, `(Q,m)=1`;
    Frobenius fixes the image of `∏_{j∈H}(X−ζ^j) ∈ A[X]`, the image w of ζ has exact order m, so `Q mod m ∈ H`; multiply. ✓
    Smith's `P = 1+ab`: all ordinary `2^r | b` since a is odd. ✓

**Numerical sanity (independent code, reviewer scratch only, not committed; mechanics in ℤ, not a test of the nonstandard
statement).** Exact-rational LLL on L for m ∈ {5,7,8,9,12,15,16,20,24}, 20 moduli each (1–3 prime factors, up to ~2¹⁴⁴):
`det B = ±n`, `S = B⁻¹TB` integral with `max|S_ij| ≤ 3` in all 180 cases, column lengths in `[0.87, 1.68]·n^{1/d}`;
200 random nonzero elements per m have positive norm. Consistent with steps 6–7 and 3.

**Smith (1993) text check** (`data/z66/ie1/smith1993_NDJFL_quadres_fulltext.md`). Line 560 is Question 5.3: "Does IE₁ (or
IΔ₀) prove that if m ≡ 5 mod 8 then −1 has no fourth root modulo m? More generally, if m = 2 r s with s odd and r finite,
then −1 has no 2 r-th root modulo m?"; line 268 (p. 430): "In ℕ we can prove that if m ≡ 9 mod 16, then −1 has no eighth root
in ℤ/mℤ … we do not even know if IE₁ proves that b > 3" (OCR). The first sentence of Q5.3 and the p. 430 case are exactly the
r = 2, 3 instances of §3. The "more generally" clause as OCR'd (`m = 2^r s`) cannot be intended literally (for r≥2 it is
trivial modulo 4; for r=1 it is false at m=2 and m=10); the reading `m − 1 = 2^r s` matches both examples. The note states its
generalization for `2^r ∥ n−1` explicitly as a non-verbatim reading. That is the correct handling. Limits: the original PDF
was not consulted (OCR only; "b > 3" on p. 430 may itself be an OCR artefact); **no literature after 1993 was or could be
checked offline**. The phrase "answers the explicit fourth-root question" is acceptable only together with the note's
"No claim about subsequent literature" — keep both in any export; no priority claim.

## Pin 1 — attempted falsifications that failed

* Composite n, n = 1, small n, n ordinary: the lemma's proof is uniform; the theorem is the classical one in ℕ.
* Non-maximal orders / non-invertible J in §2–§4: only the index `|det B'|` and a composition series are used. Fine.
* (m,n)>1: hypothesis is necessary (Φ_p(1) = p) and is used exactly at "det B' is a unit mod h" and "m invertible in A/J".
* Hidden induction under a non-E₁ hypothesis: none. All of §2 is semantic in an arbitrary model of U plus one prior
  U-theorem (LLL); §4's all-squares hypothesis is used only algebraically in the fixed model.
* Hidden nonstandard rank: none; d, m, h, A are ordinary throughout. The proof does **not** extend to m or h nonstandard
  (step 7 is where it would die); the note says so.

## Pin 1 — required / suggested fixes

* m1 (§2 Lemma statement) "unital map" → "unital ring homomorphism"; the kernel being an ideal is used.
* m2 (§2) say explicitly `B = B₀U`, `U ∈ GL_d(R)`, so B is an R-basis of L (needed for `S_j` over R).
* m3 (§2, optional) record that without "totally imaginary" the same proof gives `|A/J| ≡ ±n (h)`.
* m4 (§0) Triage `BARRIER-SCOPED` is a misfit: this is a positive theorem of U/IE₁ and a necessary condition on all-squares
  U-models (STATUS §2 item 4 context), not a no-go for a construction. Director's call; any STATUS mention must carry
  "Smith Q5.3 as read from local OCR; later literature unchecked; no priority claim".
* m5 (§4) state `(P,m)=1` (P infinite prime) and "0 included" for quadratic closure. Cosmetic.

## Verdict on pin 1

**ACCEPT-WITH-MINOR-FIXES.** The label "PROVED rel. z79 Bézout, z84 fixed-rank LLL and ordinary cyclotomic theory" is
justified for §§2–4 as scoped. This is one cross-lab review; it is not external refereeing. It does not bear on ES, on
`IE₁ ⊢ ES`, or on existence of nonresidues, and the note does not say it does.
