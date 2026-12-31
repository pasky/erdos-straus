# Hostile cross-lab review B of z136 CENTER at `1932245fe`

Reviewer: Claude Opus (side agent z136-rcenterb). Author lane: Astra. Object: `notes/z136/CENTER.md` at
`1932245fe` (diff `fe0055107..1932245fe`: the lane note only. No z136 scripts or data were added; the other two files
in the diff are z135 reviews and out of scope).

**Verdict: ACCEPT-WITH-FIXES.** One proof step in §6 is false as written: the bound `t/d≤K²` on the weighted branch.
The conclusion survives, because the true ratio is `p^{O(i)}` uniformly. Everything else I checked holds: §2 line by line,
§3, §4 and §5. This is not a proof or disproof of ES, and nothing here should be raised to the orchestrator as one.
Triage: **BARRIER-SCOPED** (as proposed). STATUS delta: none (agree).

## 1. Coverage

* **Hand-checked line by line:**
  * §1: the face table, the split formulas and normal form (1);
  * §2: all of the Theorem (2), including every case;
  * §2 "Application to X";
  * §3: the recurrence, integrality, p-freeness, coprimality, the identities in the table, the bound on Z, the growth
    lemma and (4), and the "no transfer" argument;
  * §4: all three bounds and the doubled-Y exclusion;
  * §5: the chart checks, X₁ centering, the X₂→Y calculation, the walk/minimum arguments, the tie exclusion, mark
    counting, the payment column and the two X₂ neighbours;
  * §6: Y and weighted;
  * §7: the 3361 example.
* **Inherited, not re-audited:** RAW §14; HSUPPLY §§1, 7–8, 10. In particular I did not re-audit (8), the centering
  procedure, accessibility, the "orbit = centers ∪ (0,i,j) trees" structure or the `16acJ²F≤32p²/9` estimate. I used them
  as stated. PORCH is also inherited (on its own branch, `b6cbf635e`, two Opus reviews). CENTER re-derives the b=2
  recurrence in §3, so it does not depend on PORCH beyond attribution.
* **Replays** (scratch in `mktemp -d` under `/tmp/cxr/`, `ulimit -v 1000000`, `timeout 45`, one process, each under
  45 s, exact `Fraction` arithmetic):
  1. **§3 constructions** at (p,l,i) = (5,3,3), (5,3,5), (13,7,3), (17,3,3), (17,3,5), (29,3,3), for b=1 and b=2:
     * every recurrence assertion (integrality, `p∤r`, `(As,Bt)=(st,J)=1`, the invariant equation);
     * all three source vertices are ordinary doubled vertices;
     * `Z=√C·J≤p^{i+2}`, with Z recomputed from its definition;
     * `x≥p^{2(i−b)⌈n/2⌉}`;
     * BFS of the pivot orbit to depth 6, collecting all ordinary doubled vertices. It found exactly {Y, X₂, X₂} for b=2
       and {S, S, X₁, X₁} for b=1, and the minimum x on the b=1 orbit is the §3 X₁ source. This agrees with §6.
  2. **§5 table, independently:**
     * Enumerated *all* ordinary doubled vertices (all faces, all coprime words) with x≤40 at p = 13, 17, 29 and x≤30
       at p = 37: 72, 70, 92 and 82 vertices.
     * Grouped them into pivot orbits by depth-7 BFS and tallied vertex types (X₀, X₁, X₂ by the p-exponent of the word).
     * Only these signatures occur:
       * {Y, X₂²} (3);
       * {S², X₁²} (4);
       * {S², X₁², Y, X₂²} (7);
       * {S⁴, X₁⁴} (8);
       * {S⁴, X₁⁴, Y, X₂²} (11);
       * X₀-bearing orbits with (S, X₁) = (2, 2) or (4, 4), where the X₀ count of 15 is a depth artefact of "∞".
     * The n=0 X₀ row was not observed in range. No other signature occurs.
     * Payment column (p = 13, 17): the depth-7 integral-triple search agrees with "11, or X₀ with 4+4" on every orbit, with 0
       mismatches.
  3. **§2 algebra:** over all ordered pairs of the enumerated vertices at p = 13 and 17, both orientations (10224 and
     9660 pairs), with p∤u+v at the source, I checked:
     * T is integral and divisible by g;
     * `U|L_u` and `V|L_v`, with U and V computed as least square roots;
     * (2) itself.

     138 and 82 pairs have one L vanishing. **Caveat:** at x≤40 the inequality (2) is trivially true, since
     `9p⁴≫x`. This checks the divisibility lemma and the identities, not the sharpness of (2) or its large-x regime. That
     regime is covered only by the hand check.
* **Not checked:** HSUPPLY and RAW internals; Dirichlet and reciprocity beyond the instances used; any large-x stress
  test of (2) (none is feasible by brute force); priority; the n=0 X₀ row numerically; the §7 screens beyond the 3361
  arithmetic (x=850, R=39, `5+34+3361=3400=4·5·34·5`).

## 2. Required fixes

**F1 (substantive, §6 "Weighted X,S", last two sentences).** The claim is: "The two starting x values differ by the
factor `t/d≤K²`, since each of the last two updates increases a root by at most K times the preceding maximum." This is
**false**:
* At b=1 the final update has B=C, so `r_final=(CK t_old−s_old)/p≈(CK/p)·t_old`, not `≤K·t_old`.
* The truth is `t/d=r_final/s_old<(CK/p)(K/p)=CK²/p²`. Replayed: `t/d=107` against `K²=64` and `CK²/p²=108` at
  (5,3,3); `t/d=2.67·10³` against `K²=64` at (5,3,5); and the inequality fails in all six samples.

The conclusion survives. `C<p^i` and `K≤p+p^i+1`, so `t/d<p^{3i}`, while `x_min≥p^{(i−1)²}`. Hence
`x_S≤x_min^{1+o(1)}` uniformly in p and l, and "either has the claimed exponent" still holds. Replace the sentence
with, e.g., "`t/d<CK²/p²<p^{3i}`, since the n-th update multiplies by less than `K/p` and the final one (B=C) by less
than `CK/p`". Alternatively, state the bound with `x_min` and drop the comparison.

**F2 (form, §0/§3).** "PORCH" is cited three times but has no link, and `notes/z136/PORCH.md` is not in the tree at
`1932245fe` (it lives on the PORCH branch). Add `[PORCH](PORCH.md) §1`, and note that the b=2 recurrence is re-derived
here, so the dependency is attribution only.

**F3 (form, notation collisions; recommended).** Several letters change meaning between sections:
* `B=gcd(d₀,v₀)` in §2, against the coefficient B in §§3 and 5–6;
* `U` and `V` as least square roots in §2, against the word letters in §5;
* `T` as the edit quotient in §2, against the share sum in §§4–5;
* `K=p^b+l` in §3, against HSUPPLY's `K=T₀`;
* `n=(i−1)/b` in §§3 and 6, against the mark count n in the §5 table;
* the renaming of HSUPPLY (10)'s `c,t,l` to `b,z,d`.

Rename (e.g. `β`, `𝒰`, `𝒱`) or add a one-line glossary. A reader auditing §6 against §§2 and 5 trips on these.

**F4 (wording, §1, small).** The text says the one-copy test gives ES "At X with p∤x, or at Y, or at S with p∤R". In
fact the split formulas are integral whenever `R|u+v` and `uv|budget`; the side conditions are not needed for that. If
they are meant to restrict to "ordinary" faces, say so. Otherwise drop them.

**F5 (scope sentence, recommended for §2 or §7).** Say explicitly that (2) is a *generic* isolation statement. Any
vertex with p∤u+v and `x≫p⁴Z³` is isolated. On an X₀ walk Z is invariant, so every high walk point is isolated, though
pivots reach it for free. The §3 supply matters only because its *whole* orbit (3 or 4 vertices) is high with
`Z≤p^{i+2}`.

Also say that the trivial "rewrite" edit to any target w′ costs at most `h≤H(w)H(w′)≲4Zx·H(w′)`. So the exponent gap
between the barrier `x^{1/3}` and a complete rewrite is about a factor of 3. The §7 "Gap" paragraph gestures at this
("discards most of the ratio in one step"). Stating the trivial upper bound pins how strong the barrier is.

## 3. Line-by-line notes on the main deductions (all verified unless flagged)

### §2 Theorem
* `g=EB=gcd(d₀u₀,e₀v₀)` ✓, using `(d,e)=(u,v)=1`.
* The p-free part of `gcd(du,ev)` is g, so `g|T` ✓.
* (3): `u′₀v′₀=u₀v₀d₀e₀/g²` ✓ and `g≤d₀e₀` ✓.
* The case `x′≤p/2` ✓.
* `c′≤p<2x′` ⇒ `R′≥2x′/m′` ✓, and `m(u+v)=G(4x−c)<4Z√(u₀v₀)` ✓.
* `c′m′≤p` on every face ✓. Note that `m′c` **can be p²** (X source, Y target). This is absorbed by the `3p²` in
  `|L_u|≤max(2phZ√g, p²Gh)≤3p²hZ√g` ✓.
* The identity for L_u, by expanding both row equations ✓. The three-term divisibility by U uses `E|u₀`, `u₀|x²`, `E|e`
  and `u₀v₀d₀e₀|(x′g)²` ✓.
* The one-vanishing case: `L_v=m′cG(e−d)` ✓; `√(u₀v₀)<4Zv₀` ✓; `4p⁴DZG²h²=4p⁴Z²Gh²≤4p⁴Z³h²` ✓.
* The both-vanishing case: `d=e=1`; T and G are p-units; the distinct `ν_p(m/c)∈{−1,0,1}` force the same face ✓.
* No positivity issue: both terms of L are positive, so the difference is bounded by the max ✓.

### §2 Application
* `Z=FJ√(ab)` is reflection-invariant ✓, and `Z≤2x²/3≤8p²/27<p²` at the minimum ✓.
* The exponent `p^{10}` is correct ✓. The bound is vacuous unless `x>9p^{10}`, as the note says.

### §3
* `4|p^b+l` ✓. The i are odd multiples of `(l−1)/2`, which is odd ✓.
* Every update identity ✓, and `p∤r` (b=1 final step: `B=C`, `(−C/p)=(l/p)=−1`) ✓.
* Coprimality induction ✓, and `(st,J)=1` (§6 remark) ✓.
* The table identities ✓, by algebra and replay.
* `Z≤p^{i+2}` for all l ✓: `(p^b+l)/√l≤p²+√l`.
* The growth lemma and (4) ✓. For b=1, n=i−1 is even, so the pre-final pair satisfies the bound ✓.
* The "no transfer" argument: M is the least square root ✓, using a squarefree; `x=ML` ✓.
* `st>pK` ✓ (`t≥p+1`, `r>K`), which gives `4M>p(L+1)` with large slack.
* `pc′T≡m′ (mod 4M)` ✓, and `0<pc′T<4M` on both `c′∈{1,p}` ✓ (I redid both sub-cases). Hence `pc′T=m′`, which forces
  the original Y ✓.

### §4
* First exit root `k=4x−p` ✓.
* `Q=4bJFrk−pq=qk+4b²Jr³≥7` ✓, using `Fk=aq²+br²`.
* The AM–GM step gives `z>(9/4)p^{(i+j−4)/2}` ✓.
* Doubled Y: `(uv/p)=(uv/R)=−1` ✓, with the odd primes and the 2-adic case `R≡−1/p (8)` checked for `p≡1,5 (8)`.
* The shares `G,pu,pv` give a (0,1,1) state with unit root 1. In an orbit of (1), every (0,1,1) state is a first exit,
  whose unit root is k≥3. So the exclusion holds ✓. This relies on the inherited HSUPPLY orbit structure.

### §5
* X with p|x is impossible ✓. S has p to the first power and `p∤xR` ✓.
* `χ(UV)=−χ(x)` and `χ(VG′)=−1` ✓, so `p∤V+G′` ✓.
* `z=(V+G′)/(As)=(4BJG′t−s)/p` ✓.
* X₂ goes to Y, with `As z=pV+G′` and `z=(4BJG′t−s)/p` ✓. Y has `R=(4x_Y−1)/p` and `G′|u+v` ✓.
* Marks: the S and X₁ substitutions satisfy the face equations and budgets ✓. The exit with d=1 gives Y with R=z ✓.
* The tie gives `p=4b−1` ✓. Two marks per position ✓. Both positions require a (1,1) center ✓, by monotonicity off a
  marked edge.
* The Y center is the strict minimum: `s′>max(s,2t)` uses `R≥3` ✓.
* The X₂ neighbours are distinct since `u≠v`, because `χ(uv)=−1` ✓.
* The counts 3/4/7/8/11/∞ and the payment column ✓, matching the replay in §1.

### §6
* Y: `x*/x>p³/(16Z²)` from `p(u+v)<4Z√(uv)` ✓. (5) ✓.
* Weighted: the center data `(a,b,F,q,r,z)=(A,1,B,s,1,t)`, with A=C and B=1 after the final update ✓.
* `d=s_old>1` ✓, the strict minimum ✓, n=1 and no Y ✓.
* All four Z values equal `J√C` ✓, and the minimum x is the §3 X₁ ✓.
* **`t/d≤K²` ✗ (F1).**

### §0 and the labels
* Every claim in "Result" is backed:
  * 3/4/7/8/11/∞ by §5;
  * the payment test by §5;
  * the doubled-Y exclusion by §4;
  * `x^{1/3−o(1)}` by §§3 and 6, after F1.
* PROVED (elementary, rel. RAW §14, HSUPPLY §§1, 7–8, 10, Dirichlet and reciprocity) is the right label after F1.
  Dirichlet is only needed for the existence of one suitable l. "Arbitrarily large" is unused but harmless.
* The scope is honest: only edits at designated residual ratios through vertices; nothing about arbitrary resplits;
  first departure only.
* "Review: none" must be updated after this round.

## 4. Challenges and debate (no further fix required)

* **Is (2) nontrivial?** Yes. A naive bound would compare heights of words directly. The proof needs the two
  congruence differences `L_u` and `L_v` and the "extra E" to beat cancellation, and I found no shortcut. But see F5: it
  is generic and roughly a factor of 3 from the trivial rewrite bound in exponent.
* **The edit model is narrow.** It only measures `H(w′/w)` between vertex words at the same p. An escape through a
  non-vertex intermediate, through an unmarked slot ratio, or by changing the first-denominator slot without a word
  relation is outside the theorem. The note says so (§§0, 6, 7). This is scope, not a flaw.
* **Is "as grade grows" with (4) for b=2 weak at small i?** Yes: `E=2` at i=3, while the true `log_p x≈9–10`. The
  asymptotic claim is all that is asserted, so this is fine. The constants make the bound vacuous until roughly
  `E(i)>3i+10`, i.e. odd `i≥11` for b=2 and odd `i≥7` for b=1, by (4) as stated. Consider saying where it starts to bite.
* **Falsifier screens (§7):**
  * F1: the sign argument is correct, and the construction needs `(l/p)=−1`.
  * F2: there is no 4-specific forcing, and none is claimed.
  * F3–4: no restricted-family claim; the 3361 arithmetic is correct.

  All pass.
