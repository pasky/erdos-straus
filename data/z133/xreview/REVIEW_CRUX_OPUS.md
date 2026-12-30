# Hostile review: `notes/z133/CRUX.md` at 52017bc0f (Opus 5.5, cross-lab; author Astra)

**Verdict: ACCEPT-WITH-FIXES (mathematics), REJECT the RECORD triage.** Proposed triage: **NULL** for ES. It gives new
short proofs and one small new counting lemma for structure that is already in the repository. **STATUS delta: none.**
At most one WAVES line. No CLAIMED proof, and no major mathematical flaw.

Scope of the review: CRUX §§0–5, read line by line. I compared §§1–3 against SIGNED_REFACTOR §5, WINDMILL §2.7,
FRONTIER §2.1 and the R bound of z79, and (after the parent's caveat) against z116 WINDSEMI §§11–13. The diff
64dabdfcc..52017bc0f adds no scripts or data for CRUX, so I wrote all the replays independently. They ran from a
`mktemp -d` scratch directory (`/tmp/cruxrev.*`), under uv with `ulimit -v 2000000`, as one process, each run under 45 s.

## 1. Mathematical check (hand), by section

**§1 (completion at a label).** All of the following check out:
* `p/4<x<p/2`, `(x,k)=1`, the integrality of `F=AB/x=(A+B)/k` and `E=A²/F=Ak−x=nx−pA`, and the identities (2): `nk=p+4E`
  and `nm=1+4pF`.
* `p∤nm`, and the observation that a p-slot cannot be both Type I and Type II (in Type I, `p|4A−1`).
* The converse construction. The equivalence of `n|p+4E` with `n|1+4pF` holds via `16EF=(n+1)²` and `(4F,n)=1`.
* (3) with `gz|A`. Squarefree g suffices for this.
* The Jacobi claim `(p/n)=−1`. Every prime q dividing A has `(q/n)=+1`, using `n≡−1 (q)` and `n≡3 (4)`, or `n≡7 (8)`
  when `2|A`.
* The filter (4):
  * `min(4E,4F)≤n+1`, with equality only at `E=F=A`, which happens iff `u=v=1`.
  * The smaller factor equals its least residue.
  * When `4|r`, `D≡1 (4)` and `(D,r)=1`, so `4r|(n+1)² ⇔ 4r|(D−1)²`.

Small wording fix: "A=B gives k|2, impossible" should say that `k≡3 (4)`, hence `k≥3`. The case k=1 is excluded by the
residue class, not by `k|2`.

**§2 (private p-slot).** The proof is correct.
* For `n>p`, `u=n−p≡2 (4)`, so a double needs `n,m<p`. Hence `A,B≤(p−1)/4<x`, so `E_A=Ax/B>A` and `E_B>B`. The other
  completions are therefore the small orientation, and `E′≡E (mod n)`.
* I re-derived the right-hand side of (5) independently:
  `4E_A/n+4E_B/m = 2k−p(n+m)/(nm) = k+(2p+k)/(nm) = k+(Am+Bn)/(Fnm)`, using `Am+Bn=F(8x−k)` and `8x−k=2p+k`.
* The left-hand side lies in `(0,2)` (each term is `<1` because `4E′≤n−1`). The right-hand side lies in
  `4ℤ+(3,3⅔]`, so the two cannot be congruent mod 4.
* Type I privacy: the interval-length bound `p/(3p−1)` is correct. It uses `H≥3` from `p|4A−1` and `p≡1 (4)`. It is a
  correct positive-only special case of WINDMILL §2.7 Thm 7, which the note acknowledges.
* The simultaneous-choice orientation lemma is correct but elementary. It should cite §1 (fibre ≤2) next to (5).

**§3 (classification of doubles).**
* Each auxiliary step checks out: `D≡−σ (4)`, `Q=(A−d)/4`, `ef=DQ+d²`, `e,f|Q`, `e,f>D≥3d`, `e,f|d²`, the new modulus
  D, and the condition `16e′f′≡1`.
* The inverse map checks out. The left-out step `e′<A′` holds because `e′<4Q′` follows from `f≤Q`.
* I verified the invariant `λ=Q²/(ef)`, `Q′=Q+λM`, `S=Q/λ`, the swap `e′/Q′=f/Q`, the even-index formula (7), and (8)
  (`E_big−e=na`, `F_big−f=nb`).
* The base (10) is ★ (FRONTIER §2.1) with `(u,B,C)=(4a,k,b)`. An endpoint is ≡0 (4) only on one side, so the bijection
  is fine.
* Unstated but true and worth recording: at even indices **S is a perfect square**, e.g. `S₂=(16λ+1)²`. It equals the
  `c²` of WINDSEMI (see §2 below).

**§4 (counting).**
* (11) is correct: `n≥(16λ)^{i+1}−1`; for `λ>p^{1/4}` and `i≥2`, `k≪p^{1/4}`; `S|x²` with `x=(p+k)/4`; S is monotone in
  λ; `τ(λ)` gives the splits.
* (12) is correct: `λ≪T^{1/3}` at `i=2` and `T^{1/5}` beyond. Each class costs `≤P/T+1≤2P/T`, and the sum over dyads is
  geometric.
* The bookkeeping identity "distinct p-multiples = 2·#II − #base − N(p)" and the bound `#base≤R(p)/2` both hold.

**§5 controls.** All replayed exactly (§3 below).

## 2. Priority and newness (decisive for triage)

**WINDSEMI §§11–13 (z116, cross-model accepted as RWINDSEMI #17) already contains most of CRUX §§1–3.**
* **WINDSEMI §12** proves "at most two divisors of `C²` in any single residue mod `4C−1`", with a factorization-free
  two-candidate test (15). This is CRUX §1's "at most two completions at n" together with the filter (4). The same
  bound is also in SIGNED_REFACTOR §5 (signed).
* **WINDSEMI (16) is the same recursion as CRUX (6)–(7).** Its iteration from `(a,c)=(0,1)`, `c←c+4Da`, `a←a+4Ec`,
  with `C=Dac`, small divisor `Ec²` and large `Da²`, is CRUX's recursion under `(E,D)=(a,b)`. CRUX's odd σ=+1 index is
  WINDSEMI's half-step, and `S=c²`. **Replayed:** the two agree exactly on `(A, e, E_big)` for all 36 pairs
  `a,b≤6` and 4 levels each. WINDSEMI also already has "odd-c divisor larger by qE" (= CRUX's `na`) and the fact that
  A is divisible by four (since `4|a_w`).
* **WINDSEMI §13 already implies CRUX §2's Theorem.** It shows at most two Type II triples per inverse label `[q]`, and
  a triple's two p-slot labels n and m satisfy `nm≡1 (p)`. So a star (a centre sharing both slots) would put three
  triples in one inverse class, which §13 forbids. CRUX's mod-4 argument (5) is a **new, much shorter** proof than
  §13's word combinatorics, but not a new theorem.
* WINDMILL §2.7 already has Type I privacy, as CRUX states.
* **Genuinely new in CRUX:**
  * the short proof (5);
  * the explicit pair (8), with the base identified as ★ with `4|endpoint`;
  * the counts (11) `N(p)≪p^{1/4+ε}` and (12);
  * the packaging "every positive solution at p has a private denominator";
  * the orientation lemma.
  None of these bounds a quantity listed in STATUS, gives existence, or moves B2. CRUX says the last two itself.

**STATUS test:** a number theorist reading only STATUS would not be misled or miss anything important without this
item. Hence NULL, not RECORD. SIGNED_REFACTOR's "three-vertex star" remark is about the **signed** graph and is not
contradicted: the claim of positive-sector exclusion is consistent with it.

## 3. Replays (all PASS)

**Full enumeration.** I enumerated **all** positive solutions, of both types, at every prime `p≡1 (4)` up to 15000,
using a divisor method on `(ay−b)(az−b)=b²`. That gives 41,035 Type I and 18,105 Type II triples. All of the following
hold, with zero violations:
* every solution has a private denominator;
* every Type I solution has a private p-free denominator `>p/2`;
* in Type II, A≠B, every p-slot fibre has size ≤2, and no triple has both slots shared;
* no p-multiple is shared between Type I and Type II;
* every double has `4|A` and `n<p`, descends to a start at an even index, and the forward recursion together with (8)
  reproduces both triples exactly.

There are 1,529 doubles, all base. This equals, exactly, the independently counted ★ hits with `4|u`. There are no
nonbase doubles below 15000: the first `(1,1,2)` class needs `p≡−1156 (4895)`.

**Targeted full fibre scans.** At 7 primes I scanned all `A≤(p−1)/4`, using an independent divisor search on
`(nx−pA)(npB−pA)=p²A²`. Fibre ≤2 held throughout, and the brute-force nonbase doubles equal the recursion's output:

| p | nonbase double | source |
|---|---|---|
| 72269 | `(a,b,i)=(1,1,2)`, A=1224 | — |
| 131009 | `(1,1,2)`, A=1224 | — |
| 343193 | `(1,3,2)`, A=29400 | — |
| 679249 | `(1,1,2)`, A=1224 | the CRUX control |
| 796853, 653789, 532849 | none | random primes |

**§5 controls.** All exact:
* 8521: both triples, with `68168=8p`.
* 679249: both triples, with cofactors `(1224,719352)` and `(1224,40103)`. The state chain and `4895|p+1156` hold. The
  class is 529 mod 840, `lcm=822360`.
* 241 and 409: `u=4`, x=69 and x=117.
* 2521: `v=44`, `F=11`, `E=44`, x=638.
* 3361: `v=20`, `F=5`, `E=125`, x=850.

**Not checked:**
* The comparisons with ROUTE §1, MICRO §5, FREESLOT, FLOW §18.1, SMALL, LAST, HINGE, LIFT and WILD (1).
* The remark about the "López line".
* The control primes `>10⁶` from the `λ=2,3` classes (not run).
* The asymptotic constants, beyond checking the exponents.
* Whether external literature has the matching or recursion (no literature search).

## 4. Required fixes (by location)

1. **§0 Prior comparison** (required). Add WINDSEMI §§12–13 as the prior source for:
   * the at-most-two completions and the factor-free test (§12 (15));
   * the full double recursion ((16) = CRUX (6)–(7) with `(E,D)=(a,b)`, `S=c²`);
   * the no-star / privacy consequence (§13's at most two triples per inverse label).

   Restate the novelty as: the short mod-4 proof (5), the explicit pair (8) with the ★ base, the counts (11)–(12), and
   the packaging over all positive solutions.
2. **§0 Triage and STATUS delta** (required). Change "RECORD proposed" to **NULL**. Change the STATUS delta to none. The
   Result sentence should not present privacy or matching as new.
3. **§3** (required). Note the equivalence with WINDSEMI (16) and that S is a square at even indices. Optionally add
   the one-line proof of `e′<A′` via `f≤Q`.
4. **§1** (minor). In "A=B ⇒ k|2", say that `k≡3 (4)` excludes k=1.
5. **§2** (minor). "Each option is in at most one conflict" should cite §1 (fibre ≤2) as well as (5).
6. **"Pointwise interface" paragraph** (form). Phrases like "cannot both extend across an entire edge" and "least
   residues that could pay" are opaque. Rewrite them as the plain statement "no Type II triple has both p-slots
   shared".
7. **Replay** (optional). The note ships no script. A short replay of §5 and of the brute-force matching check, as
   above, would make the controls reproducible.

Triage: **NULL** (alternative proof plus a small counting lemma; WAVES line only). Labels "PROVED elementary" are
correct for §§1–4, and the scope statements are accurate (no existence, no B2).
