# REVIEW_CUSP_OPUSG — hostile Opus review of CUSP §10 (delta fd68eedff..ebe148705)

Reviewer: Claude Opus (Pi side agent z133-rcuspg). Author: Astra. Object: `ebe148705:notes/z133/CUSP.md`. The delta
`fd68eedff..ebe148705` touches **only** this note (+28/−2). No scripts or data changed, so there is nothing to replay
from the lane. The delta consists of the new §10, the §0 label sentence on §10 and the §0 Scope sentence on distinct values.

**Verdict: ACCEPT-WITH-FIXES** (form and precision only; no mathematical error found). No CLAIMED proof, no major flaw.
Triage NULL / STATUS delta none confirmed. At most, §10 should be merged into the existing FRONTIER §6 "CM packets at fixed p"
line (GLN §3). It does not need a new line.

## 1. Coverage

Checked line by line: all of §10 (four paragraphs and the Hu comparison), plus the two §0 edits. Also checked against
the sources: SMOOTH §§0,8 ((Q), the ranges `X/Z≤Q≤XL^−20000`, `g≤L`, `0<c≤2X`, scale barrier), GLN §3, POINTWISE_TYPEII_SPECTRAL
§§2.5, 4.2–4.4, z108 HU §0, STATUS §1B (line 83), CUSP §§2, 5 (9), 8 ((16)–(19)) and 9.3, and z133 PERIOD §§1–3 on main.

Not checked: the earlier CUSP §§1–9 proofs (they are outside the delta and were taken at their interfaces), Young's theorem itself,
Hu/OAI26, and any spectral statement on growing covers (the note claims none).

Replay (scratch `mktemp -d`, uv/stdlib, `ulimit -v 2e6`, `timeout 45`, one process, under 1 s):
* **Hu identity (§10 display).** Exact Fractions over all direct levels for p≡1 (24) below 400, plus p=193, 409 and 2521,
  all `x=Gde`, both types, `z<40`, `(z,e)=1`. That is 6274 cases, all satisfying `4/p=1/x+1/(pGdj)+z²/((p/α)Gej)`. In each, the divided triple
  `(xz², pGdjz², (p/α)Gej)` is integral, sums to `4/(pz²)`, and `4·(first/z²)−p` recovers k. 0 failures.
* **Point/matrix.** For random q≤2000 with roots of `c²+4pg≡0 (q)`, p∈{10007,100003,1000003}, `qh−c²=4pg` holds,
  disc of `[q,2c,h]` is `−16pg`, and `z=(−c+2i√(pg))/q` is the root. 2347 checks, 0 failures.
* **Hecke height.** For 5000 random integral matrices of det R>0 applied to a point of height 10³, then reduced to the
  fundamental domain: the reduced height was never below `Y₀/R`. 0 violations.
* **Exponents.** With `p=Q^20`, `Y₀=Q^9` and `g,W=Q^{o(1)}`: the budget is `5−4.5+9=9.5` and the main term is `10−9=1`. Both match.

Hand checks:
* Payment ratio: `D^{.25}(w l)^{.5}w^{−1}/(D^{.5}wl)=D^{−.25}w^{−3/2}l^{−1/2}=c^{3/2}D^{.5}/√l` with `w=1/(c√D)`. Correct.
  This agrees with source §4.4's "w≫D^{−1/6} under Lindelöf" gap (`(D^{1/3})^{3/2}=D^{1/2}`).
* `Im(γz)≤1/(c²Y₀)` for nonzero bottom-left entry. Hermite form `γ[[a,b],[0,d]]` gives height `≥aY₀/d≥Y₀/R`. The branch map is a
  similarity (an isometry of ℍ), so the derivative scale is unchanged. The scaling matrices of Γ₀(N)-type cusps are rational. Clearing
  denominators gives det `≤N^{O(1)}`, so the bound also covers polylog-level charts. Correct.
* Arc: c→c+q moves Re z by 1. Lifts in one c-class mod M are spaced M. The fraction is `2X/(Mq)`, matching SMOOTH §8's
  "normalized interval length". `W=2X/q∈[2L^{20000},2Z]=Q^{o(1)}` by SMOOTH's Q range. Correct.
* Bump: mass `∫∫dxdy/y²≍W/Y₀`, `L²≍(W/Y₀)^{1/2}`, `y∂ₓ` gives `V≍Y₀/W`. Correct.
* Main term `(16pg)^{1/2}·W/Y₀≍Q^{1+o(1)}`. This is consistent with the direct count of forms with first coefficient ≍Q in the
  window, about `Q·W`. Consistent.
* Hu step: `f₃(4,n)≪n^ε` holds for **all** n in HU §0, not only primes. That is needed, since `n=pz²` is composite. The sum over z≤H≤p gives
  `≪_ε H p^{3ε}`. The map from levels to (z, designated triple) is injective up to a factor 3. The (19) count is `K p^{−o(1)}` since
  `log B, log Q=o(L)`, so excluding `≪K p^{−ε/2}` levels is negligible. Correct. The disclaimers (no `2^−m` scale, no forced
  credit of b, not used in (20)) are accurate.
* §10 ¶3 claims about (4) (det g, `|W|≤X^{1/2+o(1)}`, digit in B-congruence, `k≡−p mod 4g`) and about §9.3 (bounded rough
  divisors per z) match the proofs.
* §0 Scope edit: "§9 has its own distinct-value estimate". This matches §9's theorem and §9.3 (bounded multiplicity per z).

## 2. Critique and challenges (none fatal)

1. **The cusp argument is correct, but weaker as a barrier than it may read.** At height `Y₀≫1`, any spectral expansion is dominated by the constant term.
   The count then reduces literally to `∑_{a≍Q}#{roots in window}`, which is exactly (Q). So §10 ¶1–2 show only that spectral transport adds nothing
   branchwise. The note says "branchwise, not a no-go for cancellation between branches" and "compares expressions". That framing is
   adequate. Keep the label at Assessment and do not promote to BARRIER-BROAD.
2. **Optimism direction.** The note ignores level factors, prime restriction and noncompact support. Each of these only worsens the budget (as in source
   §4.4), so the negative comparison (a gap of `Q^{8.5}`) is robust.
3. **Source slip, not CUSP's.** POINTWISE_TYPEII_SPECTRAL §4.4 says "the c = 1 shell is the thinnest". Since `w_c=1/(c√D)`, it is the
   **widest**, as CUSP correctly says. CUSP's statement is right, and an erratum line in the old note would be appropriate. This is optional and not owed by this lane.
4. **Necessity of the Hu input.** It is worth one clause that the unconditional exponent (STATUS §1B, 6801/21497) gives only
   `H p^{0.32}`, which is useless at `K=p^{.05}`. That is why the comparison is conditional. Optional.

## 3. Required fixes (by location)

* **§0, Label paragraph for §9, last sentence.** "CONDITIONAL on Hu's pointwise count input" names the input imprecisely. Write:
  "CONDITIONAL on OAI26 truncated Vojta Thm A (K=Q, r=1) via Hu's unrefereed deduction `f₃(4,n)≪_ε n^ε` (z108 HU §0; STATUS §1B)".
  Put it on its own line, since it currently reads as part of §9's label.
* **§10, Hu paragraph, first sentence.** "the number of direct levels of unrestricted minimum at most `1≤H≤p` is at most `H p^{o(1)}`"
  should read "for `1≤H≤p` the number of direct levels whose unrestricted minimum is `≤H` is `≪_ε H p^ε`". This makes the role of H≤p and the
  quantifier explicit.
* **§10, notation.** Declare the local symbols at the start of §10, or rename them. Several clash with earlier sections:
  * D clashes with §9 (product of n odd primes) and with §2 (`D=gM`).
  * W clashes with the §2 column vector.
  * V clashes with `⌈p/(4b)⌉`.
  * d and c take POINTWISE's Type II meanings.
  * q, Q and M take SMOOTH's meanings. "The *other* Q" is flagged, but q, M and X are not.
* **§10, link `[PERIOD](PERIOD.md)`.** `notes/z133/PERIOD.md` does not exist at `ebe148705`. It exists on main (`d9dc29d8c`) and §§1–3 there
  match the cited content. Verify that the link resolves after the rebase. No other change is needed.

## 4. Triage

NULL for STATUS (Assessment plus a CONDITIONAL corollary of an external conditional count, with no record and no target change). FRONTIER: merge the
§10 point into the existing §6 "CM packets at fixed p" (GLN §3) line rather than adding one:
"q-root at height `Q^{9+o(1)}`; Hecke transport is branchwise isometric; the cusp budget is `Q^{8.5}` over main (CUSP §10)".
Review status after fixes: one internal cross-lab review (this file).
