# Hostile cross-review (Opus, round C): z122 BACK round two (§§7–10)

Object: `notes/z122/BACK.md` at `b262ade4b`. Scope: only the round-two diff `5e765f9f0..b262ade4b`, i.e. the §0 round-two
block, the screen-table edits and §§7–10. §§1–6 are taken as stated (prior review `REVIEW_BACK_OPUS.md`); here I check
only how round two uses them. The commit touches no scripts or data.

**Verdict: ACCEPT-WITH-FIXES.** The deductions hold. I found no false step in §§7–10. All required fixes are about
framing and scope. The main one: the §8 bank is heuristically *empty*, which the note does not say (fix R1 below).
Nothing here is a claimed proof of ES and none is implied. Triage as proposed: §10 BARRIER-SCOPED (one FRONTIER §6 line,
merged with ROUND §9 if it has the same root cause); §§7–9 WAVES only. STATUS delta: none (agree).

## 1. What was checked, line by line

**§7 (15)–(16).**
* Fork: `ju*−pt*=(Nj+j−Tp)/4=(j+k)/4` ✓.
* `k≡1 (4)` follows from `Nj≡p (4Tb)`, so `k≡p(1−T) mod 4Tb` ✓.
* `4k | j+k+T ⇔ k | j+T` ✓ (k odd, `j+T+k≡0 (4)`).
* I chain: `4m(w+δt)=δ(j+T)+k` with `(k,4mδ)=1` (δ|N); `j(p+N)=p(j+T)+k` with `(k,j)=1`; `4Tb | p+N` ✓.
* II: `N(j+1)=Tp+N+bz`, `b | Tp+N`, `(z,4TN)=1` ✓.
* Both sets of denominators sum to `4/p`. Integrality: `T | N+k` ✓.
* Implicit requirement: `b | k` together with `k≡p(1−T) mod 4Tb` **forces `T≡1 mod b`**. The claim `b | w+δt` also
  uses it. §8 satisfies this (`4m≡1`, `L≡1 mod b`), but (15) does not state it (R2).

**§7 finite example.** Replayed exactly (`p=35397482660569`, both k):
* primality, the class `17749 mod 44080`, j, `w=q−p`, `r=k<4w` ✓;
* Euler sign of q is −1 ✓;
* row 1 is I only, quotient 2256; row 2 is II only, quotient 17 ✓;
* the fork identities hold ✓;
* `16k²<p` fails in both rows, as the note disclaims ✓.

**§8 programming, launch and sizes.**
* (19): the overlap `4m` is consistent via `δ≡p mod 4m` ✓.
* (20): the moduli `16mL, δ, b d₀ e` are pairwise coprime and the class is reduced ✓. M has size about
  `P^{402}<p^{.0042}` ✓.
* (21): `bℓ≡p(1−4mL) mod 16mLb`, and for `t=1` this needs `4b | L−1` ✓. This gives `j≡−1 mod 4Tb` for both t ✓.
* The δ part of (21) at `z=ℓ` ✓.
* Jacobi selector: `(L/N)=(N/L)=(−p/L)=χ_p(L)=−1` ✓. Switching t flips `(z/N)` and leaves `(ℓ/N)` fixed ✓.
* (18) ⇔ `4T²A≡−1 mod N` ✓.
* Launch: `q≡−1 mod 4t` by `d₀δ≡e≡1 mod 4L`; `(v,q)=d` because `j≡−1 mod m`; `N=δ(4uv−1)`; `4mw=δj+k`; `r=dk` ✓.
  `d₀ ↦ d₀e` flips `χ_p(q)` ✓.
* Sizes: `16k²<p` (`k≤2p^{.499985}`); `r≈p^{.5028}`; `w≫p^{.507}`; `A≤p^{.499925}` ✓. Spacing
  `16mLbN≈p^{.49391}`; the window holds about `p^{.002}` members ✓.
* Uniqueness:
  * I: divisors of `ℓA` near ℓ are only ℓ ✓.
  * II: the integrality and fractional-part argument holds. The error is
    `Z/Y²+p^{.00015}·p^{.496}/Y≈p^{−.0038}`, against `‖Tp/(bℓ²)‖≥1/4` ✓.
  * `ℓ∤(T−1)p` ✓.

**§9 exponents and analysis.**
* `F∈(p^{.4952},p^{.5131})` ✓.
* Type I: `√F/J≤p^{−.113}` with `d≤p^{.13}` ✓.
* Type II: `KJ²≥Y^{3/2}`; `√(FR/(KJ²))≤p^{−.094}`; `√(K/F)≤p^{−.12}`; diagonal `R^{−1/2}=p^{−.024}` ✓. The differenced
  phase has second derivative `≍Fr/(KJ²)` ✓, and the linear twist drops out ✓.
* The bounds are absolute, so they survive the short subinterval in the second construction (I checked this; the note
  asserts it without saying why).
* Error budgets `.011775<.013` and `.016875<.020` ✓. Main term `≈p^{.4843}≫p^{.48}` ✓.
* Sieve: `s=3` at level `P^60` ✓; `δ>P^20` ✓; at most two ℓ per N ✓.
* GRH inputs at sizes `P^{10}`–`P^{200}` with the `χ_p` twist: the main term beats `√B log²p` in every case ✓. Without
  GRH the `χ_p(L)=χ_p(e)=−1` selectors below `p^{.002}` are out of reach, so GRH is genuinely used.

**§10 lemma.** Checked in full:
* the derivation of (24);
* `C≥1` (`N∤S`), `C≤N`, `(C,N)=1`;
* the case of two prices with `j=0` (`M/4≥p^{.0069}>(a−a')²`);
* the bounds `ij<Sa²` and `M≥f/(2SA²)`, then `i≤3S²A⁴`;
* λ coincidence (needs `f/N>54S⁵A^{10}`) ✓;
* the subtraction bound `10(A/N+A²N/f)` against the separation `(3S²A⁴)^{−4}` ✓;
* `C=λN ⇒ N | i` ✓.

The hypotheses hold at `ℓ | f | bℓ`, with margin `p^{.006975}` against `(40P^{30})^{20}≈p^{.006}` ✓. Note that the
lemma uses only that the residue of `−Sp` mod f is small. It does not use the construction.

**Independent replay (pure Python, Miller–Rabin and Jacobi; under 1 GB, a few seconds).** 24 random parameter sets at
toy sizes (`p≈10^{30}` hard primes, all §8 congruence rules, not the size bands), both constructions, 1440 z values:
* (15) and the coprimality hold;
* all four I criteria agree, and both II criteria agree;
* `b | w+δt`;
* launch integrality, `(v,q)=d`, `r=dk`, `4mw=δj+k`;
* the sign flips between `d₀` and `d₀e`;
* exactly one t matches the Jacobi symbol, and it has `(A/N)=−1`;
* (18) ⇔ `4T²A≡−1 (N)`;
* the fork identities and both sets of denominators.

No assertion failed. Scripts in `/tmp/rb` (not committed). Size-dependent claims (uniqueness, `r<4w`, `16k²<p`) were
checked by hand only.

## 2. Substantive challenge

**The §8 bank is heuristically empty (main point).** For fixed pins, the completion (18) at a pair (N,ℓ) is a
`δ/N`-type event, doubled by the Jacobi match. There are `≍Z/(Mφ(M)log p)` pairs. The expected number of completions is
therefore `≍δ/(Mφ(M))≤p^{−.0077}`. Even the whole parameter family (b, m, δ, L, e; about `p^{.002}` choices) leaves
`p^{−.005}`.

Without any pins, a single dyadic N band times a single dyadic ℓ band has expectation `≍(log 2)²/log p`. So a design
with fixed Z and Y misses Type I solutions on average, before any pin costs.

So "the single outstanding test" (18) is expected to fail at every pair for large p. §10's "Remaining gap" says only that
the pins "might themselves cost solutions". That understates it, and it should be quantified. This does not affect the
correctness of the theorem. It does affect the §0 reading ("live test … equality to this prime, already matched"): that
match buys a factor of 2, against a deficit of `p^{.0077}`.

**Unused pins.** `ℓ≡1 mod b d₀ e` and the b-component of `z≡ℓ mod 16mLb` play no role in (15)–(18). In (15), bz modulo
`4Tb` depends only on z modulo `4T`. They serve only to make B constant in §9, and they cost `φ(b d₀ e)≈p^{.0028}` in
pairs.

**Novelty and weight.** The supply in §9 is a fixed-p distribution statement for `−U mod ℓ` at `ℓ≈p^{1/2}`. The
Vaughan plus van der Corput treatment is standard. The "actual factor rather than a postulated prime" distinction is
correct but formal, since `ℓ | p+N` holds by construction. Triage WAVES-only is right.

**§10 scope.** "At every divisor f containing ℓ" means `ℓ | f | bℓ`; say so. The lemma is generic: any f whose `−Sp`
residue is below `f/(10SA)^{20}` allows at most one price. Stating it that way would make plain that it is a property of
small residues, not of these banks.

## 3. Required fixes

* **R1 (§10 "Remaining gap" and the §0 round-two Scope).** Add the heuristic count: for fixed pins the expected number
  of completions of (18) is `≍δ/(Mφ(M))≤p^{−.0077}`, and even unpinned single bands give `≍1/log p`. Replace "might
  themselves cost solutions" accordingly. Label it Assessment.
* **R2 (§7 (15)).** State that (15) forces `T≡1 mod b`, and that `b | w+δt` uses it.
* **R3 (§0 round-two Result).** Replace "can pay both the I and opposite II digits through any prescribed small odd b" by
  "prepays the b-parts of both the I digit and the opposite II digit". Say in the Result itself, not only in the Scope,
  that the two prime supplies come from separate constructions.
* **R4 (§8 (20)–(21)).** Mark `ℓ≡1 mod b d₀ e` and `z≡ℓ mod b` as bookkeeping pins, used only to fix B in §9, or drop
  them.
* **R5 (§8 "full class modulo 16mLbδ" and §0 "matched modulo the tilt") — minor.** Roughness does not exclude `δ²|N`,
  since `δ>P^{20}`. The match is modulo δ, not modulo the δ-part of N. (18) remains exact.
* **R6 (§10 statement).** Say "every f with `ℓ | f | bℓ`", or state the lemma generically.
* **Optional.** Match the GRH label to FRONTIER's "rel. Lean-checked Dirichlet GRH (unrefereed)". Add one sentence in §9
  that the exponential-sum bounds are absolute, so they hold on any subinterval.

## 4. Coverage and limits

Checked: everything listed in §1, the §0 and screen-table edits, and the interface with §6, i.e. (14) and the stripped
letters. The reuse is consistent.

Not checked in detail:
* the log losses and the separation of variables in Vaughan Type II;
* the exact Erdős–Turán and linear-sieve constants;
* the GRH error forms beyond the exponent comparisons;
* the EVEN §1 and ROUND §9 comparisons, which are stated as non-inputs;
* §§1–6 themselves (prior review).

No CLAIMED proof of ES. No major flaw.
