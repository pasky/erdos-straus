# REVIEW_RELAY_OPUSI — independent hostile cross-lab review of z129 RELAY (`397dfcfb6`)

Reviewer: Claude Opus (independent; author lab Astra/GPT). Object: `notes/z129/RELAY.md` at `397dfcfb6`, focusing on the
diff `adb193adb..397dfcfb6` (new §§6–7 and the §0 edits; the only file touched, no scripts or data). I re-read §§2–3 as far
as §§4–7 use them, and §§4–5 in full, since §6 builds on them and nobody has reviewed them before. §§1–3 at `a25cbebb2` were
covered by [REVIEW_RELAY_OPUSB](REVIEW_RELAY_OPUSB.md) (`451326651`); I did not redo its checks of the CHARGE lock or §3's
adaptive continuation.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §§4–7, and none in the parts of §§2–3 they use. The local
algebra of §6.1 and the local-liftability criterion of §7 agree with exhaustive replays (§2 below). The required fixes
concern labels, review state, notation, stale §0 scope text and STATUS wording. **No CLAIMED proof of ES.** Everything is
almost-all (in prime probability, or off a stretched-exponential set in each window); nothing is pointwise.
**Triage: RECORD candidate for STATUS §1D (one row), not HEADLINE** (§5).

## 1. Coverage

| item | method | outcome |
|---|---|---|
| (5): `x=GdC`, `k≡−p (4)`, `x<p<y<z`, ES identity, encoding of the columns by A,D,B,J, pairwise coprimality of D,B,J | by hand; exact `Fraction` check in the replays | correct |
| §4 admissibility rule is necessary; local tests at `l∣B`, `l∣J`, the "otherwise" case at 2, 3 (`3∣b₀` or not) and `l≥5`; the forced `p+4Gd²≡0 (3)` when `3∈S`, `3∤ADBJ` | by hand | correct; the 3-digit restriction is needed exactly when the three forbidden j-classes could be distinct |
| §4 mean `L³/(ADBJ)` up to log powers; disjointness at r through the squarefree kernel of `magnitude/(4AD²)` | by hand | correct (`g a²` with g squarefree has a unique decomposition, so no coprimality is needed) |
| §4 sharpness: ET average and Markov, SCARCITY §2 gives `ω(x)=O(log V)` for the least x (`x≤3p/4`, so `p∤x`), pigeonhole over `l≍V^{3+ε/2}` | by hand | correct. SCARCITY is genuinely needed: the trivial `ω(x)≪log p/log log p` would lose a power of V |
| §5: w-classes and count, `(w,nM)=n`; `k≡k₀ (M)` from `p+4Gd²≡wk₀ (nM)`, also for nonunit m; `m₀k₀=p+4X₀Y₀/Z₀`, so the G-class is a unit; `z≡Z₀` from the cleared equation; the `L³/M²` count; sharpness | by hand | correct. "At least (l−1)(l−2)" is right as a lower bound; the exact unit count is `(l−1)+(l−2)²` (replay) |
| §6 (8) as the exact scaled identity `4ADBJ−pJ/X−B/Y₁−D/Z₁=pADBJ(4/p−Σ1/x_i)` | by hand | correct; for `t≥1` it is also the exact local condition |
| §6.1: `g_*,c_*,v_*`; (10) ⇔ (8); `(n,b₀)=1`; `f=0` in the singular case; the regular j-prescription when `b>0`; (11): unit g-class, `g≡g_* (l^t)`, `p+4Gd²≡m(4GdBc_*−p) (l^{b+t+i})`, recovery of `C≡Bc_* (l^{b+t})`; the w-counts `l^{b+i}` and `(1−1/l)l^{b+i}` | by hand, line by line, then replays | correct |
| §6.2 mean (12): the g-cost `1/(s₀T)` after summing over w, the r-cost `1/(TB₊J₊)`, depth-zero `1/(B₀J₀)`, A and D through `φ(b₀)` | by hand | correct; n is charged once, as claimed |
| §6.2 disjointness at r across the K alternatives | by hand: same r and same `(g,a)` force the same s (`s<4Gd`), hence the same `n=P`-part of s and the same `s₀`. The small tests then determine `X,Y₁,Z₁ mod T`, using `l^i∣pj+d` from `l^i∣p+4Gd²`, before the private event | correct |
| §7 local-liftability criterion (one zero impossible; two or three zeros always liftable; no zeros ⇔ valuation rule plus (8) at precision `t′=u−e`) | brute force (`lift.py`) | **equal** to the true ℤ_l-liftable set in all 108 tested cases |
| §7 K counts and the factor `ADBJT²/K≤l^{2u}·l/(l−1)` | exhaustive (`k7.py`) | K equals the exact number of depth-t completions in every case; the bound holds and is attained |
| §7 α′/η′ bookkeeping: `(3−α′)/4−η′=(3−α)/4−η`, with `η′>0` iff `α′−α<4η` | by hand | correct |
| §§2–3 as used: `b≍U^{(3−α)/4}`, `JΛ_max/b²≈U^{−η}`, `J²/b²≈U^{−2η}`, transfer `Z^{O(J)}=exp(O(U^{1−η}))=H^{o(1)}`; uniform Bernoulli moment; reciprocal-prime BV with `q≤Z^{.11}≤(Z)^{1/2}`; BT `E(q)≪1/φ(q)`; four-s moment needs `lcm≤Z^{.008}<Z^{.01}≤G` | by hand | correct. The extra §6 multiplicities (w-tuples, class lifts, K, T) are `U^{O(1)}=L^{O(1)}`, so they are absorbed by BV's arbitrary log saving and by the `L^{O(1)}` slack in `ΣT(q)²/φ(q)` |
| periods: §6 small tests have period dividing `s₀PBJT²` (times T for a choice function); each centered factor also has the period r | by hand | correct; polynomial in Z |

**Replays.** All runs were in `mktemp -d` scratch `/tmp/relayI.Z0wwM4/` (not committed), with `uv run --offline
--no-project`, `ulimit -v 2000000`, `timeout ≤300`, one process each, under 1 GB:
* `lift.py`: for `l^u ∈ {2,4,8,3,9,27,5,25,7,11}` and up to 18 primes p, the true liftable set (all `x≤y<l^N`, `N=u+2…u+5`,
  z solved l-adically, all permutations) against the note's criterion. 108/108 equal.
* `con6.py` (1500 random single-prime instances, `l∈{2,3,5,7,11}`, `t≤3`, all column shapes; 1372 regular, 46 singular)
  and `con6s.py` (1500 forced-singular instances, `l` odd, `b∈{0,1,2}`, `i∈[1,t]`). Each instance builds g, w, s, a prime
  r and a prime p by CRT exactly as §6.1 prescribes, then checks integral k and C, the ES identity, `x<y<z`, the exact
  valuations `(v(ADB),v(ADJ),v(ABJ))` and the unit parts `X,Y₁,Z₁ mod l^t`. 0 failures out of 3000, 0 skipped.
* `k7.py`: §7's K and its cost factor, against exhaustive enumeration of depth-t unit triples, over 9 values of `l^u` and 7
  primes. All asserts pass.

**Not checked:**
* the absolute constants and log powers in (4) and (12);
* BV/BT/Bernstein beyond their standard statements;
* Liu II §§6.3, 9.5;
* SCARCITY §2's proof (I used only its statement, which is cross-reviewed);
* the ET theorem number (I relied on the repository's convention that ET Thm 1.1 is `Σ_{p≤N}f(p)≪N log²N log log N`; the
  argument needs only this average);
* any instance with two or more marked primes at once (the CRT independence is by construction and was not replayed);
* external priority;
* §§1–3 beyond review B.

## 2. Substance: the sharp points I stress-tested

1. **The singular case (11)** is the delicate step. If `l^i∥m` then m is not a unit, and n must divide `p+4Gd²` before
   the private event. (11) builds this in. I verified the four claims: the g-coefficient `4Ad(d−wBc_*)` is a unit; its
   solution is `g_*` mod `l^t`; the identity `p+4Gd²≡m(4GdBc_*−p)` holds; and dividing by m loses exactly i digits, which
   is why w is taken to precision `b+t+i`. The forced-singular replay exercises exactly this, including `b>0`.
2. **Charging n once.** Summing over the `≈n∏l^b` w-tuples cancels the g-modulus excess `n∏l^b`. The r-class mod `l^{b+t}`
   carries no factor n. Hence the per-prime cost is `l^{b+2t}=l^{e+2t}`, as in the regular case.
3. **Disjointness with K alternatives** would fail if two alternatives could share an index and both pass their small
   tests, because they share the private event. They cannot: the index together with p mod `l^{b+2t}` determines the local
   quotients (§1 table).
4. **The §7 criterion.** "Liftable" was the place I most expected an error (zero residues, l=2, three equal maxima at 3).
   It matches the brute force exactly. Equivalently, the residues determine each `1/x_i` to precision `l^{u−2v_i}`, and
   the condition is `v_l(4/p−Σ1/x_i)≥u−2e`.
5. **Quantifiers.**
   * §6's list of requests and K-choices is fixed before p is sampled, and is periodic in p mod T.
   * §7's union is over `Σ_{M≤U^{α/2}}M³` requests, with activity periodic mod M.
   * `p>Z^{100}` makes p coprime to every M and every small modulus.
   * The lower mean is used only at unit digits, which all primes `>Z^{100}` have. The upper mean is valid at all digits,
     as the moment bound needs.

   All of these are fine.
6. **Exponent.** The 3/2 and 3 in §§4–7 are threshold exponents for log-height and modulus, matched on the upper side
   by the ET mean `≈log³p`. No constant is claimed, and the note says so for §7.

## 3. Required fixes (by location)

1. **§0 Review: "none" is stale.** Cite REVIEW_RELAY_OPUSB (`451326651`, §§1–3 at `a25cbebb2`) and this review (§§4–7).
   State that §§4–7 have one cross-lab review.
2. **Review B's fixes are still unapplied at `397dfcfb6`.**
   * Its fix 1 is mandatory: the §0 Scope phrase "does not … give compact REMDESC states" is false (B exhibits compact
     states). Replace it with B's wording.
   * Also outstanding: B's fixes 2–7. These are the CHARGE §3 substitution and size display; definitions of arrow, graph
     and "released"; the comparison with the known `exp(−c(log H)^{3/4})` interval bound; naming the slots of the
     "common divisor `DaG`" sentence (§1, ambiguous); notation; and §0 constants and ineffectivity.
3. **§0: §§5–7 have no Label lines.** Add:
   > Label (§§5–7): PROVED rel. BV (ineffective), BT, Mertens, the divisor bound and the §§2–3 moment/transfer; sharpness
   > rel. Elsholtz–Tao's prime average (cite it as such), Markov and PNT. SCARCITY is not used.

   In §4's label, state that SCARCITY §2 enters only the sharpness.
4. **§6 Theorem / §7 Theorem: "with the same interval exceptions as §4".** Write "with an exceptional set obeying the
   same bound". The sets differ, since they are unions over more requests.
5. **§5 sharpness.** Replace "At least `(l−1)(l−2)`" with the exact `(l−1)+(l−2)²`, or keep "at least" and add "(exact
   count …)". This is optional, since the lower bound is all that is used.
6. **§7 statement.** Define "locally liftable" before the theorem with the explicit criterion (§2 item 4 above). Without
   it the reader must reconstruct the proof's case split. Say explicitly that zero residues are realised with valuation
   exactly u (or `u+1` at 2 in the all-zero case). Supply needs only existence.
7. **Notation (now worse than at review B).** The following are overloaded:
   * J: the moment order and the ownership factor;
   * T: the type (§1), the multiplicity T(q) and `∏l^{t_l}`;
   * C: the cofactor `(pj+d)/m` and the "fixed C" exponent in §6;
   * M: §2's forbidden integer and §§5,7's modulus;
   * X: the dyad parameter (§4) and the normalized unit (§6);
   * Y: `U^α`, against Y₀ and Y₁;
   * N: §2's sieve modulus and the success count.

   Add a symbol table or rename.
8. **Screens.** The F1–F4 table addresses §1 only. Add one line for §§4–7: assertions only at primes in an interval
   (almost all). No claim at composite 4545, at squares, or for numerator 8. No fixed-p local-global statement (as already
   said in §4 for Bright–Loughran).
9. **§0 STATUS delta wording** (see §5).

## 4. Labels, scope, falsifiers

* "PROVED rel. …" is appropriate for §§4–7 once fix 3 is made. The ET input concerns only the sharpness, and so does
  SCARCITY for §4.
* The scope statements in §4 ("one triple at a time", "not strong approximation at a fixed input", "density upper test is
  not a pointwise bound") and §6 ("no simultaneous guarantee over all functions") are accurate and should stay.
* Falsifiers: nothing is asserted at 131, 241, 4545, 409, 2521 or 3361, or at any fixed p.

## 5. Triage and STATUS

* **Triage: RECORD (new almost-all theorem about ES solutions), STATUS §1D, one row; not HEADLINE.** It says nothing new
  about the existence of ES solutions. Its ES corollary is weaker than the known 3/4 interval bound. The architecture is
  the standard 3/4 moment architecture with local bookkeeping. The genuinely new content is the **sharp** statement that
  almost every prime has no local obstruction at any modulus up to `(log p)^{3/2−o(1)}`, matched by the solution-count
  ceiling. A number theorist reading STATUS would plausibly want that, so one compressed row passes the STATUS test.
* **Before promotion:**
  * a second independent cross-lab review of §§4–7 (AGENTS §3 asks for one; I recommend two, given the "HEADLINE"
    self-label);
  * a bounded priority search: residue and valuation distribution of ES solutions; local-global / Brauer–Manin for
    `4/n=1/x+1/y+1/z` (Bright–Loughran arXiv:1908.02526 and citing works); ET's results on solutions in progressions.
    The note makes no priority claim.
* **STATUS text, suggested:**
  > (z129 `notes/z129/RELAY.md` §§4–7, PROVED rel. BV (ineffective), BT, Mertens, divisor bound; sharpness rel. ET's prime
  > average, Markov, PNT and z128 SCARCITY §2; cross-review owed) In prime probability, the least M prime to p for which
  > some ℤ_l-liftable residue triple (sorted slots) mod M is attained by no ES solution is `(log p)^{3/2+o(1)}`, even
  > restricted to Type II. The least missed height of admissible exact valuation columns (height `∏l^{max(1,e_l)}`) is
  > `(log p)^{3+o(1)}`. The supply side holds off `O(H exp(−(log H)^{(3−α)/4−η}))` primes in any window of length H.
  > Almost-all only.

  The current delta says "At almost all primes", which is acceptable, but it omits the label and the review state.
