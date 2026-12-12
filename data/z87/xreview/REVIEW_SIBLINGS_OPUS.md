# Hostile cross-lab review (Opus) — z87 SIBLINGS R1

**Assigned commit:** `91f4b84de` ("z87 SIBLINGS: certify all-path ranked defect traps in both divisor modes") plus the
correction commit `d9e3d9b8f` (ESCAPE erratum + WAVES z86 line). I reviewed the worktree at `7f27b1973`. Here
`git diff 91f4b84de HEAD` is empty on `notes/z87/SIBLINGS.md` and `scripts/z87_siblings*`; the only other change is the
unrelated `scripts/z87_switch.py`.
**Rules:** `campaign-z86/REVIEW.md`. **Dependencies:** `notes/z86/ESCAPE.md` §§1,7–8 (the rule under test),
`FOREST_DEEP_ASTRA.md` §2 (five-slot word lemma), `scripts/z86_escape_rank.py` (the ESCAPE engine that `_test` imports).
**Verdict summary:**
* §1B explicit trap: **ACCEPT, CERTIFIED**, independently replayed.
* ESCAPE erratum `d9e3d9b8f`: **ACCEPT**, and the master files are consistent.
* §1A packet criterion and sign restrictions: **ACCEPT, PROVED (elementary)**.
* §§2–3 conditional traps: **ACCEPT, CONDITIONAL on Schinzel H** (Dickson for d>1).
* §4 two-row amendment: **ACCEPT**, explicit escape and conditional failure.

There are **no required fixes**; optional wording items are in §7. Triage METHOD-CX and "STATUS delta: none" are right. The
correction to the z86 open-target line has already been applied.

## 1. The rule audited
ESCAPE §7, as SIBLINGS §1 restates it:
* Start at least nonresidue q with no bound.
* Orientations are a | p+y with a<p and χ(ay)=−1. Set t=⌊b/y⌋+1 and f=ty−b. Use only t < incoming bound.
* f=1 is a word exit. When f>1 and t≥2, go to z=ad<p for every d|f with χ(d)=+1 (with or without d=1), carrying bound t.
* At y≡3 (4), the three face stops apply regardless of bound.

The conjecture that SIBLINGS targets is the "Gap and next attack (CONJECTURE)" paragraph. It sits physically under
ESCAPE §8 but concerns the §7 rule: "from q at least one path using just d>1 and full faces wins at every Mordell-class
prime". SIBLINGS restates this faithfully. Using max-bound dominance per state is sound: a larger bound gives a
superset of moves with identical child bounds.

## 2. §1B explicit trap at p = 152217035788476481 — independent exact recheck
**Independent implementation** (ephemeral `/tmp/rv/indep.py`, not committed per review rules; written before I read the lane scripts; it shares no code with
them):
* Primality is proven: deterministic 13-base Miller–Rabin below 3.3·10²⁴, and a recursive Lucas n−1 certificate above.
  SymPy supplies only factor proposals.
* For each state it does a full divisor enumeration of p+y with both orientations, with no √-pruning.
* It runs a BFS in both modes with re-queueing on bound improvement.
* At every reached state it also records **unranked** words (f=1 at any t), to test robustness.
* It runs a complete face check at every y≡3 (4): A/B reduced and all d|B² tested against d≡−B (A), with each hit verified
  by `Fraction`.

Results, all matching the note:
* p is prime and Q=1569247791633779 is prime, with p=97Q−82. p mod 840 = 361 ∈ 𝔐, and the least nonresidue is 97.
* **d≥1 mode:** 8 queue removals and 8 states {97,1,2,41,82,1261,Q,67Q}. **d>1 mode:** 6 states (1 and Q omitted).
  Both modes have 0 ranked words, 0 unranked words and 0 face hits.
* The note's table is exact. At 82 the orientations are (97, t=19137168190656, f=13) and (Q, 2, 67). At 1261 they are
  (1, 120711368587215, 373), (2, 60355684293608, 817), (41, 2944179721640, 778) and (82, 1472089860820, 389). The first two
  exceed the cap T=19137168190656. 389 is a negative prime, so the active children are 41 and 82 only.
* At Q the three faces have B factored as follows:
  * B=3·5·67·71·73·7380917311·p, with 2187 divisors of B²;
  * B=3·5·257·307·619·535523·p, with 2187;
  * B=3²·5²·7³·19·389·104692351544139637426501, with 4725.

  In all three cases zero divisors satisfy d≡−B (Q). Every factor is Lucas-certified.
* **Robustness beyond the note's claim:** no reached state has a word even with the rank cut ignored for words. So the
  trap does not depend on whether the f=1 exit is rank-restricted. It does depend on the rank cut for children: unranked,
  1261 → 373 escapes (§4 of the note).
* The ES witness (u,v,t)=(3,2201387,23048656111) satisfies p=tuv−u−v and 4|tu−1. With m=(tu−1)/4, the decomposition
  4/p = 1/(mv) + 1/(mv(tv−1)) + 1/(pm(tv−1)) holds exactly. **ES holds at p.**

**Lane replay** (all green):
* `z87_siblings_cert.py` reproduces the same rows and face counts. Its Lucas `certify` (one witness per prime of n−1) is
  a valid BLS criterion. Its invariant asserts every child lies in the 8-state set with a bound at most the listed cap,
  so it is rank-monotone and correct.
* `z87_siblings_test.py`, run from the repository root: both modes win on all 85 controls. The two planted primes give
  `proper` closed after 6 removals. For `all`, 101704449252224641 gives the word at y=1, a=14051 (as stated), and the
  main trap is closed after 8 removals.
* The ESCAPE engine `run` (a third implementation of the rule) agrees.
* The sieve emits 5 candidates ≤1.6·10¹⁷, including both planted primes.

Extra check: I ran the ESCAPE engine on the three other sieve candidates. Each escapes at y=1 or y=2 through a word
whose b is a negative prime factor of p+2 or p+1. This is exactly the §1A "2|R ⇒ no negative prime may divide p+2"
obstruction, so it confirms that §1A's simultaneous-sign conditions are the operative ones.

## 3. §1A packet criterion and sign restrictions (PROVED, elementary) — checked line by line
* **(R,h)=1.** A common factor g would divide p+R and R, hence p.
* **Every divisor of R is a positive pivot at Y=qh.** p+qh ≡ 0 (R), and R<q.
* **Rank comparison.** The cross-multiplied difference is p(r−h)+rY−hR. With |rY−hR|<q³ and p>4q⁴ its magnitude exceeds
  qhR, so the floors are strictly ordered by the sign of r−h. r=h is impossible because (R,h)=1. The bound ad≤RY<p holds.
* **V=1+qk** holds because (p+Y)/R ≡ −1 (q). Then f_r = r+q(rk mod h) with no extra carry, since r+q(h−1)<qh.
* **Gcd reduction.** g=(r,f_r)=(r,m_r) is correct. For f_r = g·f_{r/g} the note omits a step that I supply:
  * write (r/g)k = hm′+e;
  * g | m_r = gm′+⌊ge/h⌋ forces ⌊ge/h⌋=0, i.e. ge<h;
  * hence rk mod h = ge and m_{r/g}=m_r/g, which is coprime to r/g.

  The claim is correct; see optional item O1.
* **Criterion ⇔.**
  * At a primitive index, every positive d>1 dividing f_r is coprime to r, so the child is fresh. A composite f_r always
    has such a d.
  * At a non-primitive index with f_{r/g}=ℓ a negative prime, every positive divisor of gℓ divides g, because g<q≤ℓ and
    divisors of g are positive.
  * The parity remark (q odd, defect even and >q) and the k=0 ⇒ word remark are correct.
* **1012321 example.** (q,R,h)=(11,9,4); the r=1 defect is 23, a negative prime; the r=3 defect is 25=5², with χ(5)=+1.
  Independently recomputed.
* **Backward sign restrictions.**
  * **Word at d.** At d|R (state reached from (q,1) with bound ⌊p/q⌋+2), a negative b|p+d with b≡−1 (d) yields a word:
    a=(p+d)/b is negative, hence ≥q, so (b+1)/d<⌊p/q⌋+2.
  * **d=3 or 4.** These follow from (p/ℓ)=(−d/ℓ).
  * **d=8.** For ℓ≡5 (8), use 3ℓ. Here 3 | p+8 because p≡1 (3) in 𝔐.
  * **d=1.** The argument is the same.
  * **Privacy.** Negative prime factors of p+d are private to d because |d−d′|<q.

  All correct.

## 4. §§2–3 conditional traps (CONDITIONAL on Schinzel H; Dickson for d>1)
**Closed-set argument.** I checked each state given the prime conditions:
* **q.** p+q=2P with χ(P)=χ(q)=−1 forced. The orientations are a=1,2 with defects R,s, so the children lie in {1,2,s,R}.
* **R.** p+R=qQ. The pivots are q (defect −Q mod R = h=73) and Q (rank 2, defect j=919). Both are primes <q, hence positive.
  χ(Q)=−1 is *forced* by the stated residues: Q≡7 (16) and Q≡436 (509²) give (−R/Q) = −(436/509) = −1. I checked this
  separately; the note states it only implicitly.
* **Y.** p+Y=RU with χ(U)=−1 forced, so the pivots are a∈{1,2,s,R}. Their defects (31177, 56359, 25693, 53617) depend only
  on Q mod 16·509²·73·1117. I recomputed them independently from the four stated residues, and they are stable along the
  progression. The "negative" signs come from the CRT residues mod each G-prime (lane script asserts).
* **1, 2, s.** The cofactor signs are forced by χ(p+y)=χ(y).
* **Q and jQ.** These leaves have bound 2. A rank-one word would need Q−1 | 100 or jQ−1 | (a nonzero constant), which is
  impossible for large Q.

**Face algebra.** B=6mN, with residues u, v/24 as stated. The s-adic valuation and sign argument in all three cases is
correct, and the lane script confirms that the rational differences are nonzero (max numerator 67132291477 ≪ Q). The 2-,
3- and 5-adic valuations of all ten divided forms check by hand at the stated residues. Q≡3 (4), p≡1 (16), and Y, q, R, s,
1, 2 and jQ are all ≢3 (4).

**Schinzel / Dickson admissibility.** Every prime ≤1117 divides M. Each divided form is a unit mod those primes on the
progression, because c_i·ℓ | M. For ℓ∤M the product polynomial has degree 11<ℓ and a unit leading coefficient, so there is
no fixed prime divisor. The quadratic qQ²−RQ+1 has nonsquare discriminant 1031856, so it is irreducible. Least
nonresidue q follows because p≡1 (8) and the QR conditions hold at all odd r<q, with (p/q)=−1. Hence p∈𝔐 automatically.

**ES solubility.** p≡−4 (1123) and p≡1 (4) make t=(p+1127)/4492 integral. The identity
4/p = 1/(1123t−1) + 1/(pt) + 1/(pt(1123t−1)) holds for p=4·1123t−1127; I checked it exactly.

## 5. §4 two-row amendment
**Derivation.** p=qRT−Y−R gives b=r(qT−1) and t_r=⌈rT/h⌉, using r<q to absorb r/(qh) unless h | rT. Then f_r ≥ q+r > 2r.
At z=(R/r)f_r the Y-pivot has rank ⌈t_r/f_r⌉ = ⌈rT/(hf_r)⌉ ≤ ⌈T/(2h)⌉ (nested-ceiling identity). Correct.

**Explicit numbers, recomputed independently.**
* At z=373 the Y-pivot rank is 323622972084 ≤ ⌈T/26⌉.
* The a=97 orientation has rank 4207098637088 < T and defect 42; χ(6)=+1.
* At 582, a=3671 has f=1 with rank 71245246147.

**Conditional failure in §2.** All four Y defects there are negative primes, including the inactive r=509 and r=1018. The
amendment therefore adds no state. Correct.

## 6. Erratum `d9e3d9b8f` and master consistency
* The ESCAPE erratum sits immediately before the refuted CONJECTURE paragraph. Its scope ("even allowing d=1 and all three
  face stops") is accurate and stronger than the conjecture's d>1. It correctly says the three-step lemma and the 50
  controls stand.
* `git grep` over README, STATUS, WAVES, FRONTIER, paper/README and OPERATIONS finds the target quoted only in the WAVES z86
  `→` line, which is corrected. STATUS and FRONTIER do not quote it. This satisfies AGENTS §2 "Errors".

## 7. Optional changes (none required)
* **O1** (§1A): add one line justifying f_r=g·f_{r/g}, namely ge<h because g | m_r (see §3 above).
* **O2** (§2): state explicitly that χ(Q)=−1 is forced by Q≡7 (16) and Q≡436 (509²). As written, "Q negative" is used at
  the R-row without comment. If χ(Q) were +1 the trap would only get stronger, but the text should say which case holds.
* **O3** (§3): the d>1 mode never reaches y=1, so the form (p+1)/2 can also be dropped there (Dickson on 6 rather than 7
  forms). This is harmless as written.
* **O4** (WAVES z86 `→` line): "the §7 ranked sibling target" could read "§§7–8", because the conjecture paragraph lives
  under the §8 heading.
* **O5** (§1B, optional strengthening): the trap also has no *unranked* f=1 word at any of its 8 states, as found by this
  review.

## 8. Not checked
* Schinzel H and Dickson themselves (conjectural inputs).
* No independent rebuild of the full 192-prime CRT. I used the lane script, plus my own recomputation of the residues that
  determine the defects and χ(Q), plus hand valuations.
* No independent rerun of the 85 controls; that was a lane replay only.
* Sieve completeness, which is not claimed.
* Priority outside the repository.
* No Lean (none claimed).

**Independent coverage:** the full §1B trap in both modes, all faces, the ES witness, §1A algebra, the §4 numbers, the §2
defects and χ(Q), and the §3 word identity.
