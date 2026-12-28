# Hostile cross-lab review: `notes/z124/OFFAXIS.md` at e054a6963 (Opus)

Reviewer: Opus (Claude), independent of the Astra author. Object: `git show e054a6963:notes/z124/OFFAXIS.md`. The commit
diff `903e8d724..e054a6963` touches **only** that note: no scripts or data were committed.

**Verdict: ACCEPT-WITH-FIXES (all minor, form/scope).** No mathematical error found. Every displayed identity and
example was replayed exactly. The central theorem (§3: at most two reduced exchange orbits per trace N across **all**
splittings h, a common h, no direct circuit at an inverse trace) and §4 (at most one Type I payment per trace; Type I
and Type II trace sets disjoint) survive an exhaustive check at every prime `p≡1 (4)` below 11000 (§3 bound, common h)
and 8000 (Type I/II statements). They fail at a composite, as they should. This is not a CLAIMED proof of ES and the
note does not present it as one. Triage **BARRIER-SCOPED** confirmed (one FRONTIER §6 line, same root cause as the
SWITCH/SEAM same-solution transfers); the §5 transfer is a single example, not coverage. STATUS delta: none.

## 1. Line-by-line check of the deductions

**§1 (channel, exactness).** By hand:
* Parity: r even ⇒ `4|ph` ⇒ `4|h`, contradicting `(r,h)=1`; so r is odd and `ph≡−1 (4)`, so `h≡3 (4)`. ✓
* (2) sums to `(ph+r²)/(pKxy)=4/p`, and `J=pKs²`. ✓
* (3): the r-roots have sum `4Ksx` and product `4Kx²+ph`, and `r′≡−r (h)` keeps `(r,h)=1`. ✓
* Reduction window: with `u=2√K x/r`, `ph/r²=2√N u−u²−1`, and the inequality in (4) is `(u−√N)(u−1/√N)≤0`. ✓
  Hence `p≥2Knxr(1−1/N)>Knxr`. ✓
* `F=(4Kx²+r²)/h=4Knrx−p` (substitute `ph`). Then `F≡3 (4)`, `(F,2Kx)=1` and `−K≡(r/2x)²`, so `(K/F)=−1`. ✓
* `(K/p)=−1`: the Kronecker character `(4K/·)` has modulus 4K and is even because `4K>0`; `F≡−p (4K)`. ✓
* `p|h` ⇒ `(−K/p)=1`, a contradiction, so `p∤N` and `K>1`. ✓
* Propagation of p-unit coprimality along the orbit. ✓

The enumeration asserts `(K/p)=−1`, `K>1` and `h≡3 (4)` on every packet (§3 below).

**§2 (chart).** By hand:
* M is integral: `Kx+τr≡0` and `r+4τy≡(r²−4Kxy)/r≡0 (h)`. `det M=(4Kxy−r²)/h=p`. M≡I mod 2, and both diagonal
  entries ≡ r·h ≡ −r mod 4. ✓
* `B^{−t}A^cB^t = I+2c(2t,1)ᵀ(1,−2t)`, so `B^{−τ/h}A^{−nh²}B^{τ/h}=I−2n u(h,−2τ)` with `u=(2τ,h)ᵀ`, which is
  `W A^{−n}W⁻¹` for any W with second column u. A completion in Γ(2) exists by Bézout plus a parity choice. ✓
* Normalizing W (strip left B, right A) is a B-conjugation, τ↦τ+jh. ✓
* (6) is cyclically reduced: the runs are `B | A…B | A | B…A`, with 2m=2k+2 runs and m odd. ✓
* Converse: `tr Y=2−4Kn²h′²` forces `|h′|=h`. Comparing the bottom rows of `M′X=ZA^{−nh²}M′` gives `α=r/h`,
  `β=−2Kx/h`, and the determinant gives (1). ✓

**§3 (Theorem).**
* `ker M mod p` is an X-eigenline because M has rank 1 mod p (`p∤r`).
* The disc is `16N(N−1)`. "If the two lines coincide the discriminant vanishes" holds because `x≡y (p)` ⇒
  `p|(N−1)r²` ⇒ `p|N−1`. True, but terse (fix F3).
* Equal kernels ⇒ `M₂ adj M₁≡0 (p)` ⇒ `M₂M₁⁻¹∈±Γ`. ✓
* Direct channel: MINWIND §6's chart has the same `X=F^gG^{gL}` (F=A, G=B per MINWIND l.31; the squarefree
  normalization of MINWIND §7 gives g=s, L=K), det p, ≡I mod 2. ✓ Abelianization alone already excludes conjugacy:
  the A-sums `−sD` vs `−n` force `hD=1`, impossible since `h≥3` (fix F4).
* Mark bound: pair i with −i; `b(ζ^i−ζ^{−i})` is purely imaginary, so `Re(ζ^{−j}T)=−Kn` and T≠0. The points `ζ^{−j}T`
  are distinct, and a line meets a circle at most twice. ✓
* Non-power: a rotation symmetry of order e has `e|m` (it preserves letter type), so e is odd ≥3, giving ≥3 marks. ✓
* Centralizer: `[2y,−r]X=[−2x,4Ksx−r]`, which is (3) composed with the swap. ✓

**§4.** At r=1 the quadratic `4Kx²−4Ksx+ph+1=0` pins x once h is pinned. ✓ The 3361 tuples were checked:
`4·79·9·13=3361·11+1` and `4·55·18·101=3361·119+1`.

**§6 (7).**
* `p≡4Knrx (F)` ⇒ `px/(nr)≡4Kx²≡−r²`. ✓
* Valuation window of `xρ/(nrσ)`: exactly `[−v(Knrx), v(Knrx)]`, so the reduced `a/b` has `ab|B=pKnrx`.
* All of `B`'s primes are units mod F. ✓
* The two-term split pays `F/B=4/p−1/(Knrx)`. ✓
* Replayed: 317 oriented packets at p∈{397,733,1009,2393,3461}. Every one of the 255 intersections found in (7)
  produced a verified exact ES solution.

## 2. Independent replays

All replays use exact integer arithmetic, `uv run --offline --no-project python`, one process, `ulimit -v 2000000`, each
run under 60 s.

1. **Exhaustive reduced-packet enumeration.** For `p≡1 (4)` prime below 11000 (659 primes, 47014 traces), the
   enumeration loops over K squarefree, n, x and r with `p/4<Knrx<p`, takes `h=(4Kx²+r²)/F` and requires `x≤y`,
   `r≤2Ksx` and `(r,h)=1`. It is complete by (4), which was re-derived above.
   * No trace has more than two orbits.
   * h is unique per trace.
   * There is at most one r=1 orbit per trace.
   * `(K/p)=−1`, `K>1` and `h≡3 (4)` always hold.
2. **The §3 algorithm, replayed from scratch.** For every packet at every prime below 6000 (21166 packets, cyclic words
   up to 150 runs), the replay:
   * builds M, computes `Y=MXM⁻¹/p` and decomposes it in ⟨A,B⟩, verifying the product;
   * cyclically reduces with the conjugator tracked into M;
   * tests every B-run mark (the −Kn run, the antipodal −n run and inverse flanks) and rotates via `L⁻¹M`;
   * reads off the packet and reduces it by (3).

   **The number of marks equals the number of orbits, and the recovered orbit set equals the brute-force set at that
   N, in every case.**
3. **ES classification.** For all primes `p≡1 (4)` below 8000, the replay enumerates all solutions of `4/p` (by the
   divisor method) and checks:
   * every Type I solution maps to a unique `r=1` reduced packet with the same `X,Y`;
   * the counts match both ways;
   * no two Type I solutions share a trace (19212 solutions);
   * Type II traces `Y+Z` never coincide (8628 solutions) and are disjoint from **all** inverse traces;
   * for `p<1300`, all MINWIND (6) direct-channel traces `g²CD` are disjoint from all inverse traces.
4. **The §5 example, verified exactly.**
   * 16101961 is prime by trial division and ≡1 mod 840.
   * (1) holds and `(r,h)=1`. The packet is reduced after sorting, with minimum root 5545.
   * `M₂` has det p and is ≡I mod 2.
   * `W₂=R⁻¹ZP=[19249,−28910;28478,−42771]` and `M₂XM₂⁻¹=ZR⁻¹ZRZ⁻¹R`.
   * `LM₂X⁻¹=[206175,−52;313618,−1]` gives `(x,y,r)=(99817,156809,1)`, and the three denominators sum exactly to 4/p.
   * The word has 18 runs and marks {0,6}.

   At 733 both packets satisfy (1) and are reduced, and the algorithm gives exactly marks {0,6} with those two orbits.
   The quoted ET solution `1/184+1/(184·733)+1/(92·733)` was checked.
5. **The Ω claims of §2.** Ω was computed by the WINDSEMI §5 product law (`Ω(A^t)=sgn t`, `Ω(B^t)=0`, correction
   `−sgn(c_Mc_Nc_{MN})`). It gives `Ω(X^j)=2j−1` and `Ω(Y^j)=−2j+1` for j=1..5 on all 270 packets at 5 primes.
6. **Composite falsifier.** At `2465=5·17·29`, the trace `N=18723=3·79²` has **three** reduced orbits with the same h:
   `(K,n,h,x,y,r)=(3,1,79,1,23778,301),(3,1,79,2,8609,109),(3,1,79,9,1808,23)`. So the bound genuinely uses primality,
   through the two-eigenline step. At 4545 (the note's F3 control) the bound happens to hold (19 traces, ≤1 orbit
   each), so 4545 does not discriminate.

## 3. Substantive challenge: how much does the switch buy?

* **The orbit count does not depend on p (a reviewer corollary, rigorous from the note's own §§2–3).** Since
  `r²≡−4Kx² (h)`, we have `(2τ)²≡−K (h)`, and the orientation swap sends τ to −τ (`y≡−x (h)`). So Y, and with it the
  number of marks, depends only on `(K,n,h,±τ)`, with τ ranging over square roots of `−K/4` mod h. This is a finite set
  of classes per N, independent of p. By the converse in §2 every mark gives a packet at the *same* p. Hence the number
  of orbits at `(p,N)` equals the number of marks of the word, a function of the trace and its root class alone. A
  second orbit exists exactly at a p-free set of "two-mark" classes; p decides only *whether* the second root is 1.
* **Empirically this set is very sparse.**
  * Over the 659 primes `p≡1 (4)` below 11000, only **15 of 47014** traces have two orbits.
  * These cover only **4 distinct N**: 95922, 1474245, 6013512 and 50997387. Each always has the same root class and
    always two orbits (8, 1, 4 and 2 primes respectively).
  * 7 of the 15 have a payer; 8 fail in both orbits.
* This sharpens the note's own caveats ("even two orbits need not pay", "no general supply") into a stronger barrier
  reading. Same-trace parabolic recentering offers **at most one** extra chance, only at a fixed sparse p-independent
  set of traces, and never at the generic trace. It cannot be a forcing mechanism at a prescribed prime without an
  input that selects the trace.

  Recommend adding this corollary (it is one paragraph) and the counts as EVIDENCE.
* **Context (unverified, for the author).** All splittings at N yield primitive representations of p by index-h
  sublattice forms `Q/h` of the single discriminant `16K(N−1)`, where `Q(x,r)=−4Kx²+4Ksxr−r²`. The disc is independent
  of h, and `(16K(N−1)/p)=+1` follows from §1. The classical count `1+(Δ/p)=2` of representation classes suggests a
  classical shadow of the ≤2 bound. It is not immediate, because the exchange group may have index >1 in the automorph
  group, and the 2465 counterexample shows the prime count is essential. No priority claim is made, so this is
  optional.

## 4. Required fixes (by location)

* **F1 §0 Label.** The winding-one / Ω statements of §2 use WINDSEMI §§5–6 (Ω and its product law). Add it to
  "PROVED rel.", or scope §2's winding sentence as rel. WINDSEMI/EISEN. The theorem of §§3–4 does not depend on it.
  Say so.
* **F2 §0 screen F3.** Replace or augment the 4545 control with a composite where the conclusion **fails**: 2465,
  `N=18723`, three reduced orbits (above). Say that the failure is located at the two-eigenline step.
* **F3 §3 proof.** Spell out the eigenline step: "`x≡y (p)` would give `p|(N−1)r²`, hence `p|N−1` and a zero
  discriminant; otherwise the two orientations realize both eigenlines."
* **F4 §3 proof, part 1.** Add the one-line abelianization argument (A-exponent sums `−n` vs `−sD` would force
  `hD=1`). It makes part 1 independent of the run-structure comparison.
* **F5 §1.** Change "`N≥9`" to "`N≥9K`; `K>1` (below)". Cosmetic.
* **F6 §6.** `Div(B)` is defined, but (7) uses divisors of `Kx²` and `Kn²r²`. Define Div(·) generically. State
  explicitly that (7) is a *necessary* condition for failure (sufficient for payment), not an equivalence.
* **F7 §0 screen F2.** "No transfer at 241" is cryptic. Say "no trace at 241 has a second orbit (exhaustive
  enumeration)". This was confirmed: the first two-orbit prime is 397.
* **F8 (recommended).** Commit a replay script for §5 and the 733 example, with the exhaustive per-trace orbit count,
  and add the p-independence corollary of §3 above with its counts as EVIDENCE. Not required for the PROVED label,
  since the examples are by substitution.

## 5. Coverage

**Checked:**
* All of §§1–4 and §6 line by line, by hand.
* All numerical claims in §§4–5.
* The Ω values of §2 on examples.
* Exhaustive finite tests of the §3 theorem, the §3 algorithm and the §4 consequences in the ranges stated.
* MINWIND §6's chart conventions (F=A, G=B, the same X, det p, ≡I mod 2), as far as part 1 depends on them.

**Not checked:**
* The identification `4ν=Ω∞(X)−Ω∞(Y)` via EISEN (5) and the "signed period" interpretation (relied on its cited
  reviews).
* MINWIND §6's own proof (it has prior cross-model reviews).
* The Screen-paragraph comparisons with SWITCH, SEAM, WINDSEMI and EXIT.
* `p≡3 (4)` (out of scope).
* Any search for how the §5 example was found.

## S1. Supplement: author pin 50fba4e3b (supersedes e054a6963)

**Final verdict on 50fba4e3b: ACCEPT.** I rechecked only the delta: `git diff e054a6963..50fba4e3b`, which again
touches only `notes/z124/OFFAXIS.md`. Triage BARRIER-SCOPED; STATUS delta none.

* **F1 (label): fixed.**
  * WINDSEMI §§5–6 and EISEN §§5–6 are now scoped to the §2 winding identification only.
  * ET was added for §4.
  * §§3–4 are stated to be independent of the winding identification, which is correct.
* **F2 (composite): fixed.** The 2465, `N=18723`, `h=79` triple `(x,r)=(1,301),(2,109),(9,23)` with `y=79r−x` matches
  my data. It satisfies (1) with `K=3,n=1`.
  * Extra composite recheck: in the §4 theorem the Type I trace map **does** collide at composites. At 2465, N=968 and
    N=288 each get two triples; at 3485, N=648 does. At 4545 and 1105 nothing collides.
  * So "at a prime" is load-bearing there too, and the new §4 statement is correctly scoped to primes `p≡1 (4)`.
* **F3 (eigenline step): fixed.** The note now says `p∤2s`, and that `x≡y (p)` ⇒ `p|N−1` gives a single eigenline. ✓
* **F4 (abelianization): fixed.** The sums `sD=n` and `sC=CDn` give `hD=1`, and also `D²=1`. Both were checked by hand. ✓
* **F5 (`N≥9K`, `K>1` forward reference): fixed.** The parity argument is rewritten and correct.
* **F6 (Div): fixed.** (7) is now explicitly a necessary condition only. ✓
* **F7 (241): fixed.** It is now labelled EVIDENCE with a pointer to this review. This is accurate: the first two-orbit
  prime in my enumeration is 397.
* **New §4 theorem (rechecked).** It covers the injective map from unordered ES triples to N, the two type formulas
  (different rational functions; same SL₂ trace word) and the claim that the two types are exhaustive. "At least one
  p-multiple" holds because `4XYZ=p(XY+YZ+ZX)`; "three" fails because `4≤3`.
  * All of this agrees with my p<8000 replay: no Type I collision, no Type II collision, and no Type I/II overlap.
  * The scope is correct.
* **Review line.** It accurately describes the scope of this review: I relied on the EISEN/WINDSEMI signed-period
  identification rather than re-deriving it.
* **Not addressed: F8 (recommended).** There is no replay script, and the p-independence corollary of §3 above is not
  added. The label now honestly says "no committed replay script". This is optional and does not block acceptance; I
  still recommend the corollary for the FRONTIER §6 line.

Not rechecked in S1: the unchanged sections (covered in §§1–2 above) and review B.
