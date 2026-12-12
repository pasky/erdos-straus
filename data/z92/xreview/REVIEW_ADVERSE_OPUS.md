# Cross-lab hostile review (Claude Opus) of z92 ADVERSE R1a

**Assigned:** `282fc806a..404eaf7e6` (one commit, `404eaf7e6`: `notes/z92/ADVERSE.md`, `scripts/z92_adverse.py`).
Read via `git show`; no uncommitted changes reviewed. **Dependencies:** none external (elementary arithmetic); the script
reads `data/z58/screens/*.txt` (present at the base `282fc806a`).
**Replay coverage:** author script replayed verbatim (8 s); independent engine written from scratch (different
core algorithm: decomposition-count peeling instead of `T←T∩(T+T)` iteration; pair-sum set for zero triples);
independent exact-`Fraction` check of all §2 block edges and of every ES solution at 11 primes; T′ at 577 checked
separately. All scratch was in `/tmp/rev92`, with each run under 90 s and `ulimit -v 900000`.

**Verdict:** §2 **ACCEPT** (PROVED, elementary, correct; NULL triage correct; no STATUS delta).
§3 Test R correctly labelled open. Its **EVIDENCE line needs a REQUIRED rescope**: the 308 "nonempty T" cases are all
lifts of **one** primitive core, and R holds on those lifts automatically (§B below). No master-file promotion is
warranted. Nothing here bears on ES itself. No CLAIMED item.

## A. §1–§2: directed link, strong components, arithmetic implications

Checked line by line.
* **Equivalence.** A zero-sum `a+b+c≡0` in ℚ/4ℤ with a,b,c ∈ A has a positive integer sum `4m`, m ≥ 1. Dividing by `pm`
  gives an ES solution, and conversely. ✓ The identity `A = {p/d: p∤d} ∪ {1/d}` holds. ✓
* **No loops.** p/d ∈ 4ℤ would force d | p, giving p or 1, both ≡ 1 (4). ✓
* **No opposite pairs.** `(4x−p)(4y−p)=p²` ✓. *Gap (REQUIRED, one line):* "both positive" is asserted, not justified.
  * Mixed signs give a negative product.
  * If both are negative, each `|4x−p|<p`, so the product is below p².
  * When both are positive, the factors are ≡ 3 (4), while every divisor of p² is ≡ 1 (4). ✓

  As the note says, primality is used here, and §2 depends on it (F3).
* **Cross edges.** Failure of ES forbids every A→−A edge, since `u+(v−u)+(−v)=0`. ✓ Negation reverses arrows. ✓
* **The block B.** J=(p−1)/3, D=(p−1)J. I checked each identity exactly:
  * `p/J = 3+1/J`, so the edge 1→1/J holds.
  * The step `h/(i(i+1))` works for h ∈ {1,p}.
  * `p/D − 1/J = 1/D`.
  * `p ≡ 1 (4)`.
  * The edges −1→−1/2→1/2→1 hold.

  By `scripts/../block.py` (scratch), **every** chain edge is in A for p ∈ {73, 97, 193, 241, 313, 337, 409, 433, 457,
  577, 601}. This uses an independent membership test: `r/s ∈ A ⟺ ∃k: (r+4ks) | ps`. ✓ B is strongly connected, and so
  is −B; −B reaches B.
* **Amplification.** `p/4 < x ≤ 3p/4` ✓. `4x−p ≡ 3 (4)`, so it is ≥ 3 ✓. `2px/(4x−p)` decreases in x, with its maximum
  `p(p+3)/6` at `x=(p+3)/4` ✓. The inequality `p(p+3)/6 ≤ D` holds iff `p²−7p+2 ≥ 0`, i.e. for p ≥ 7, so the stated
  p ≥ 73 is more than needed ✓. The cross edge `p/x → −p/y` has difference `≡ p/z` ✓, and x < p, so p/x is p-free ✓.
  Replay: across all ES solutions at the 11 primes above, `y_max ≤ p(p+3)/6` holds, every solution yields a legal cross
  edge, and no two-term solution exists. ✓ The converse (a path 1⇝−1 contains an A→−A edge) is correct.
* **Distinctness within each family.** If p∤i,i′ and `p/i ≡ p/i′`, then `ii′ | (i′−i)`, which forces i=i′. ✓ Cross-family
  coincidences (for example p/1 ≡ 1/1) are correctly not excluded. The count is Ω(p²). ✓ The statement that this does
  *not* give Ω(p²) solutions is correct and honest.
* **What §2 actually says.** It says **ES(p) ⟺ B and −B lie in one strong component ⟺ 1 reaches −1 in the link.** This is
  an exact reformulation with no new arithmetic content, which matches the NULL triage. *Optional clarity fix:* state
  that in the full Cayley digraph of ℚ/4ℤ on A, everything is trivially strongly connected, because 1 ∈ A has order 4
  (1→2→3≡−1). All the content therefore lies in restricting the vertices to A ∪ −A. The note defines this restriction
  correctly, but never says it is essential.
* **Prior art (repository only).** `git grep` finds no earlier ℚ/4ℤ link or strong-component formulation. The repo's
  zero-sum memos (`BRAINSTORM/z31_zero_sum.md`, `s6_divisor_pigeonhole.md`) are about (ℤ/e)^× targets, a different
  object. The y-bound is the classical `y ≤ 2px/(4x−p)`. No literature survey was done.

## B. §3 Test R: scope, replay, pressure controls

**Scope.** V is exactly the image of A ∩ L⁻¹ℤ/4ℤ under multiplication by L. ✓ The definition of the largest closed T and
its existence are correct: unions of closed sets are closed, and the iteration converges to the greatest fixed point.
The script's `closed` and `hit` implement `T∩(T+T)` and zero triples (repetition allowed, which is right). ✓ For the
residue sweep:
* the residue a runs over units ≡ 1 mod gcd(4L,24) with gcd(a,L)=1, i.e. exactly the residues of primes p ≡ 1 (24)
  (Dirichlet) ✓;
* q = 3 is correctly ignored, since (p/3)=1 ✓;
* q | L, so "t mod q" is well defined ✓.

On logic, R ⇒ (a nonempty top-layer T forces a solution) is correctly stated as a contrapositive, with neither half
claimed. ✓ The source-component argument is correct, and 0 ∉ V rules out singleton cycles. ✓

**Replay.** The author script gives `231181 210768 308` exactly. My independent engine gives `231181/210768/308`, with
0 violations. The p=409 core `{1,2,4,5,9,10,18,20,36,45}` (= all of V, silent) checks out, as do (409/5)=+1 and
(577/5)=−1. For **T′ at 577, L=140**, I checked that T′ ⊆ V, T′ is closed and silent, `T′ = G ∪ 17G` with
`G={1,2,4,5,7,10,14,20,28,35}`, `14+70+476 ≡ 0 (560)` (that is, `577/5+1/2+1/10 = 116`), and `17·33 ≡ 1 (560)`. ✓ The
"early kill of the intrinsic version" is valid, and the note correctly says it is not an R counterexample. Both primes
are listed (★) zeros in `data/z58/screens/star_prime_zeros.txt`. ✓

**REQUIRED rescope of the EVIDENCE line (main finding).**

*Reduction (elementary, checked).* Let g = gcd(T ∪ {4L}). Because a is a unit and t ≡ a·e or e with e | L, we get g | L.
The map `t ↦ t/g` identifies `V(L)∩gℤ` with `V(L/g)`. So the largest core at L is the g-lift of the largest core at
L/g, and silence at L implies silence at L/g. Hence:
* a negative q dividing g gives vanishing mod q **automatically**;
* a violation of R at L yields a violation at the primitive level L′ = L/g ≤ L.

R on `L ≤ 1200` is therefore equivalent to: *no **primitive** (gcd 1) nonempty silent core at a grid L′ ≤ 1200 with a
negative q.*

*Replay census (independent engine; `struct.py` in scratch).*
* **All 308 R-tested nonempty cores are the lift `(L/20)·{1,2,4,5,9,10,18,20,36,45}` of the single primitive core at
  (L′=20, a ≡ 9 mod 80).** This is the same core as the note's p=409 "comparison" example. There, q=5 is positive, so
  every negative q divides L/20 and R holds trivially. In other words, the 308 cases contribute **zero** non-trivial
  confirmations, and "No R violation" is an **absence** statement.
* Over all of `L ≤ 1200`, including all-positive grids, nonempty silent cores reduce to exactly **5 primitive bases**:
  (20, 9), (156, 25), (272, 33), (600, 49), (780, 649).
  * All 5 have all-positive q.
  * **All 5 residues are squares mod 4L′** (roots 3, 5, 47, 7, 83).
  * Three are literal odd squares (9, 25, 49).

*Pressure control.* On all-positive grids, 631 of the 871 nonempty silent cores have some t ≢ 0 mod some q. So the
positive-character analogue of R fails, as it should. But these 871 are again lifts of the same 5 bases, so this
control is also really about 5 objects. The data support the stronger statement "a nonempty silent core forces
a ≡ □ mod 4L′ at its primitive level" (this implies R) exactly as well as they support R. The test has therefore not
yet separated R's character condition from F1-type square mimicry. *(Reported observation only; not pursued.)*

*Required text change.* Replace "308 had nonempty T. No R violation" with roughly this: *"all 308 are lifts of the
primitive core at (20, 9 mod 80), where R holds trivially. At L ≤ 1200 the only primitive nonempty silent cores are
5, all at square classes mod 4L′ with no negative q, so R is untested by any primitive negative-q core in this range
(absence evidence)."* Label: EVIDENCE (weak).

**Optional.**
* Cite Lemma CT (FRONTIER §4 item 1) as the motivation for (p/q) = −1. CT says every ES solution needs a nonresidue
  prime ℓ, and (ℓ/p) = (p/ℓ) because p ≡ 1 (4).
* §0 should mention Test R (open) and its EVIDENCE label. At present §0 covers only §2.
* The script's block checks (`J+p==4J+1`, `D//J+1==p`, `p(p+3) ≤ 6D`) are algebraic identities that hold for every
  p ≡ 1 (3) with p ≥ 7. Calling them "checked at 14 and 30 in-scope controls" (F2/F4) overstates them: they restate
  data and do not screen anything.

## C. Screens and labels
* F1 (no negative q at odd squares) ✓.
* F2: the move fails mod 8 ✓.
* F3: opposite-pair exclusion uses primality ✓. Note that at composites with a factor ≡ 3 (4), A ∩ −A ≠ ∅, so the link
  dichotomy itself breaks.
* F4 ✓.
* B1–6 and the "proposed next attack" are assessment and speculation, plainly marked ("No assertion that this is
  typical"). The 577 split data `17=7+10, 33=5+28, 17·33=561` is correct ✓.
* Labels: §2 PROVED (elementary) is correct. Triage NULL and STATUS delta none are correct. Test R "(open)" is correct.
  The EVIDENCE label survives only after the rescope above.

## D. Not checked
* External literature priority of the ℚ/4ℤ link (repository grep only).
* R beyond L ≤ 1200, or with actual primes in place of residues.
* Whether the 5-base/square-class pattern persists.
* The "proposed next attack" construction in general.
* The B1–6 paragraph beyond reading.
* Review of the uncommitted tree.
