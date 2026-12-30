# Hostile cross-lab review: z134 ANCHOR (`17dcb27a2`)

Reviewer: Claude Opus 5.5 (side agent z134-ranchor). Author lab: GPT (Astra). Object: `git show 17dcb27a2:notes/z134/ANCHOR.md`;
the diff `2585d112f..17dcb27a2` contains **only** this note (no scripts or data), so the author has no computations to replay.
Imports read at `2585d112f`: FUSE (in full), CUT §2 (excerpts). Not read: KIT §7.2, GRAFT, ONETAG, TENSOR, LIT_UPDATE §6A.

**Verdict: ACCEPT-WITH-FIXES.** No CLAIMED proof, no major flaw. One invalid sub-derivation, in §4 (7). It can be repaired
and its bound survives. The rest is presentation and scope. Triage **METHOD-CX** (Theorem B), plus a NULL-class strengthening
of FUSE's necessary condition (Theorems A and C). STATUS delta: none (agree).

## 1. Coverage

| part | how checked |
|---|---|
| §1 payment, tag hypothesis, Theorem A statement | line by line by hand; payment identity replayed |
| §2 (inverse argument, (1), (2)) | line by line by hand; toy replays of the lemma chain |
| §7 Theorem C, (11), (12), pruning | line by line at parameter level |
| §§3–6 Theorem B | structural and parameter-level pass of every step; one error found (§4 (7)) |
| §8 screens | read |

Not checked: the internals of FUSE §§3–5 and KIT §7.2 (Kummer/Hecke), including whether §7's "slight extension" really goes
through inside FUSE §4's Kummer sums. I checked only that every counting step quoted there leaves α free. Also not checked:
CUT's E-selection, GRH/ERH, Bonferroni constants beyond the order of magnitude, onset, priority.

## 2. Replays

Script in a `mktemp -d` scratch dir (`/tmp/anchor_rev.T4Px9x/chk.py`, not committed, uv + sympy, `ulimit -v 2e6`, under 45 s, one process).

* **§1 payment:** 1,054 hits `m|F` with `m≡−1` or `−p mod b` (40 primes `p≡1 mod 840` near 8.4·10⁵, g=1,2, t<60). In each case
  * `1<k<p` and `k≡3 mod 4`;
  * `gt|x`, and `j=(V+t)/k` is integral;
  * the identity `4/p=1/x+1/(pgtj)+1/(pgVj)` holds exactly.
* **§2 lemma chain:** 60 random lists (s≤8) in `ℤ/m₁×ℤ/m₂`, |G|≤180. All of the following held:
  * Loomis–Whitney `∏|S_i|≥|S|^{s−1}`;
  * `∑δ_i≤log|S|`;
  * `E_ν(1−Re χ(x_i)^j)≤jδ_i` for j=1,2,3.

  The ratio `E_ν∑‖χ(x_i)‖/(1+log|S|)²` was at most 0.052, consistent with (3).
* **lcm combination:** 2,000 random pairs of characters of `ℤ/m`. In every case some `c<40` gives `ord(αβ^c)=lcm`.
* **§4 (7) derivation:** refuted, see F1. Exhibit: `q=7, b=3, c=10, Tu=7`. Here `c|qTu+1=50` and `c≡b mod q`, but
  `7∤b²(Tu)²−1=440`. Of 162,483 random cases with `c=b+hq`, `c|qTu+1` and `Tu<10⁶`, the claimed divisibility failed in
  162,435. The corrected relation `c | h−bTu` held in all of them.

## 3. §§1–2: Theorem A (main substance), checked sound

* **Payment.** `F≡p mod b` since `4gt²=bt`. Because `4|b` and `p≡1 mod 4`, `b∤p+1`. Hence `1≢−p` and `F≢−1 mod b`, which
  gives `k>1`. This step is implicit in the note.
  * `k≢F`, since `F/k≡3 mod 4` as well. So `k≤F/3<p` by `F<p+X²`.
  * `(k,b)=(F,b)=(p,b)=1`, and `k|F+k=4gt(V+t)`.
  * The identity is correct.
* **Tag hypothesis from FUSE §5.** FUSE (7)/(8) and §5 bound the absolute Fourier sum over **all** characters of order ≤K.
  The dual of an exponent-≤K quotient is contained in that list, so coverage needs only that sum to be <1. That is correct.
  The ψ term is nonnegative at targets in `ker ψ`. Agreed.
* **Loomis–Whitney deletion.** Correct, and it does not need LIT_UPDATE:
  * the projection of a lexicographically first representation is the first representation on the remaining slots;
  * so `|π_i(T)|≤|S_i|`;
  * `δ_i≤1−|S_i|/|S|` because `S_i+x_i⊆S∩(S+x_i)`;
  * `∑δ_i≤log|S|` by `1−y≤−log y`.
* **Translation, Parseval and (3).** These are correct. `E_ν(1−Re χ(y))=|(S+y)∖S|/|S|`, with telescoping over j. The
  averaged geometric series is ≤1/4 when `‖θ‖≥u` and `J₀≥2/u`. The tail integral gives `δ(1+log 1/δ)`.
* **Chernoff split, Markov on H, and coset density >1/2.** Correct. Here `ν(Hᶜ)≪l²/(l³/4)`. The projection onto H is
  coset averaging, and the energy ratio is the point-weighted mean of coset density. The sumset of two >½ subsets of
  cosets is a whole coset, by pigeonhole.
* **Reserve correction.** This is the step I stress-tested hardest. One fixed product r of reserved slots is applied to the
  whole coset `cH^⊥`, with the representative c chosen so that `cr∈Γ₀`. Then `cH^⊥·r·q₀=−c′H^⊥` with `c′∈Γ₀` holds as
  sets, and there is no need for `H^⊥⊆Γ₀`.
  * The tag hypothesis on `Γ/(Γ∩H^⊥)` gives an even τ with `τc′∈Γ∩H^⊥`, so `−τ⁻¹∈−c′H^⊥` and the product is −1.
  * For `D′=P·bank` an odd number of q is forced mod 8. Correct.
* **Exponent, lcm and combination.**
  * The exponent is the lcm of the generators' orders.
  * O(l) greedy steps suffice, because the lcm at least doubles at each step.
  * For each prime of the lcm at most one class of c is bad, as an 𝔽_r-linear condition.
  * A dimension-1 sieve on `c≤l^9` handles r≤l², and the O(l) larger primes delete O(l⁸) values.
  * The phase total is `O(l·l⁹·l³)+O(J)≤l^15`.
* **(2).** The mean phase distance is at most `jhl^15/N`, so `|E|≥1/2` for `j≤N/(20hl^15)`. These powers are distinct
  since `ord>K≥N`. The diagonal bound `binom(N,h)≥XN²` follows from the choice of h and `log h≤2w`. `N≥n` dominates every
  power of l. Correct.

**Assessment.** The step from FUSE's `∑(1−ηReχ)≤5l` (Cauchy, √N) to an **absolute** phase sum of `l^{15}` on the whole
divisor list is genuine. This holds even for `D′=P·bank`, so it strictly supersedes FUSE (2)–(3) on the same inputs. It
remains a one-sided test: no upper collision bound is proved. The §0 wording is accurate.

## 4. §7: Theorem C, checked sound at parameter level

* **(12).** `b−εc=RqP_*u` with `|u|<P_A/(8R)`. A is nonempty because `RqP>4X`.
* **The case |A|>3J/4.** The sign data fix both roots mod `Pq>32X`. The Hoeffding tail `exp(−J/8)` beats `R²K^{99}`.
* **The remaining A.**
  * u is fixed mod `P_A` by the A-digits of q, with pass probability O(1/R). This includes the case `P_A<R`, where no
    nonzero u exists.
  * y divides u. This uses `q∤b`, `y∤RP`, and y frozen before the complementary digits.
  * The complementary cosine second moment over at least J/4−o(J) tags, followed by Erdős–Turán, gives
    `O(1/(Ry)+e^{−.03J})`.
  * The majorant depends only on the complementary digits, so charging q by its unit digits is legitimate.
  * Totals: `4^J(log P)/R·(1/(RW)+e^{−.03J})≪4^JR^{−2}K^{−99}`, since `log R≤.00045J` and `log K=o(J)`. Correct.
* **Pruning.**
  * Sampling at rate `K^{20}/D₀` gives an expected `≍δU₀K^{20}` edges.
  * Conflicts cost `U₀K^{−59}`.
  * Truncation costs `U₀K^{20}/C_δ` by the binomial second moment, since the per-q mean is O(K^{20}).
  * The iterated deletions cost `U₀K^{19}+c_δ·O(U₀K^{20})`.
  * Edge counting then gives `≫_δU₀` q-vertices. Correct.
* **"Must be cycles".** Correct: both minimum degrees are ≥2. A consistency cross-check against Theorem B: pruning
  cascades the planted tree away (leaf b have I_b=1, outside the tier), so the dichotomy between B and C is real.
* **The large-coordinate extension.** In FUSE §5 the small-conductor case bounds the conductor by `4Rz₀d` whatever the
  order of α. (7) is a product `|Γ_α|·#β`, and §4 treats α as a fixed phase. So the extension is plausible.
  It is, however, an **asserted adaptation of FUSE §§3–5**, re-proved here only by the sentence-level argument. See F3.

## 5. §§3–6: Theorem B (dependency check)

Neither §§1–2 nor Theorem C depends logically on §§3–6. §7 only reuses §4's discrepancy technique, which it re-derives.

Theorem B checks out structurally:
* **Scale freezing:** `X=m+1/3` keeps the endpoints at distance `≥1/(3P)`.
* **(5) and the full class C:** all tags split, there is no ψ, and ★ holds via `11|p+1`.
* **The (6) exception counts:** `2^{l^.25}≫Pl log X`, and Rankin gives `X^{.995+o(1)}`.
* **The two-q observation.**
* **Root discrepancy given the parent's root:** the q-coordinate is dropped.
* **§5:**
  * the box sizes and C_j bounds;
  * the per-(u,T,ε,j) count of q, using ≤j preimages and `q<M`;
  * Markov over boxes;
  * box/fibre equidistribution under GRH;
  * the ≤2/3 fibre density on intervals of length ≥2;
  * generation via `.8^{N−2}·8X→0`, since `N≥n≫l`.
* **§6:**
  * the lift counts;
  * `q²∤F`;
  * t₀ supply and the `b²−16H²` exclusion;
  * `(A,b)≤X^.01`;
  * Bonferroni truncation at `L^.4`, with all moduli `Y^{o(1)}` (and A·u·b at most `Y^.6`);
  * closure;
  * the e-list from programmed primes;
  * the −1 and −p cost sums, `LX^{−.04}` and `L²X^{−.19}` per vertex, against at most `L^.2` vertices.

The §0 mass `X^{−.999}` matches `L^.2·D₀` divided by the supply.

Theorem B is consistent with Theorem A: a one-box bank plus a frequency-1 character on a large coordinate gives a phase sum
`≈N·m_i^{−.2}`, as A predicts.

## 6. Required fixes

* **F1 (§4, the sentence after condition 2: "a violation gives `q|b²(Tu)²−1`").** This is **false** (§2 exhibit). If
  `qTu+1=ck`, one only gets `q|b²k²−1` with an unbounded k. Replace it with the following. Write `c=εb+hq`, with
  `0≤|h|≤P/8`. Then `hq≡−εb mod c`, so `c | εbTu−h`, which is a nonzero integer since `|h|<b` and has log `X^{o(1)}`. Now:
  * count only **admissible** c (`ω(c)≤l^.25`), since the others are already charged to condition 1. There are `X^{o(1)}`
    such divisors, by the same argument as for (6);
  * `(c,h,ε)` determines q;
  * the total is `|𝒯|·X^.05·P·X^{o(1)}=X^{.05+o(1)}`.

  The stated cost survives, so Theorem B is unaffected once this is fixed. Note that the order of conditions matters:
  (7) must be counted after admissibility.
* **F2 (§1, the payment paragraph).** Add the one-line reason for `k>1` and `k<p`. Use `4|b` and `p≡1 mod 4`, so that
  `b∤p+1`; and `F/k≡k≡3 mod 4`, so that `k≤F/3`.
* **F3 (§0 Label/Review, and §§1,7).** State explicitly that two extensions of FUSE §§3–5 are this note's own, unreviewed
  except by this pass:
  * order-≤K characters rather than quotients of size ≤K;
  * the β-order-only list.
* **F4 (§3, "Use D,E from FUSE §2, taking the optional CUT test for E…").** Clarify whether CUT's E sign test depends on p.
  If it does, say that only R's size and prime ranges are used, and that "a FUSE preparation" in Theorem B means the
  incidence preparation without the optional diffuse branch. I could not verify this from CUT at the depth reviewed.
* **F5 (§0 Label).** Add Hoeffding/Chernoff and the dimension-one lower sieve for t₀ (§6) to the list of inputs. This is
  cosmetic.

## 7. Challenges and debate points (not required)

* **What Theorem B shows.** It falsifies a *local* forcing principle only. Its p are ★-soluble, and the tag clause holds at
  1−o(1) per q, not at every b. The note says both. Agreed; there is no overclaim.
* **Whether the gain matters.** Theorem A's gain (√N → N^{1−o(1)}) does not change where the method ends. One still needs
  an upper collision bound `N^.99/|Γ|` for actual bank products mod 4b at a prescribed p. Theorem B shows that local
  structure cannot supply it, and Theorem C reduces the global case to a positive-density, min-degree-K^{19} subgraph
  with aligned phases. Calling C a "different picture" is fair. It is a necessary condition, not progress toward an
  exclusion, and the note does not claim otherwise.
* **Priority.** The §2 lemma (absolute phase concentration of the Fourier mass of subset-sum sets, via Loomis–Whitney)
  likely has antecedents in the inverse theory of subset sums. There is no priority claim. If promoted beyond WAVES, a
  literature pointer would be prudent.
* **Falsifier screens (§8).** Fine. Theorem B is an existence statement over varying p and is correctly scoped so.

## 8. Triage

METHOD-CX: one FRONTIER §6 line, merged with the FUSE/TENSOR "local diagonal forcing" root cause. Theorems A and C go on
the WAVES line only. STATUS delta: none.
