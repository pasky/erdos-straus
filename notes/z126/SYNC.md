# SYNC — synchronize the first returns, not just the padded ones

## §0

Result (extension): At each prescribed small-window start and finish there are exponentially many returns without **either** internal portal at one subpower odd winding (depending on the prescriptions); for matched ends one may require symmetry.

Label (extension): PROVED rel. the §0 inputs below, plus the class-number formula and Siegel lower bound for discriminant `−4p` (ineffective). Internal only. Review of §5 owed.

Scope (extension): No internal portal even after retiming. Repetition elsewhere allowed; no simplicity, minimality or edge-disjointness claim. The simultaneous version at a single winding across *all* prescriptions still permits E. This strengthens the plain multiplicity statement, not the winding exponent or the disjoint-middle construction of FREEFORM.

Result: At every sufficiently large prime `p≡1 (4)` all ordered factorizations in all `0<e≤c_ε√p`, `e≡3 (4)` windows occur as starts at **one common subpower odd winding**, simultaneously with arbitrary finishes from the same pool, without internal O visits even after retiming; all the choices use one negative Fricke midpoint.

Label: PROVED rel. [CONTROL](CONTROL.md) §§1,4–5 (audited at `f6bf5b9ce`, integrated with fixes at `fbb2b057f`; in particular the explicit ordinary arms and clearance there, relative to FREEFORM (14)), [FREEFORM](../z123/FREEFORM.md) §§6–12 including (14) and the Duke input for generic negative midpoints, [THREE](../z122/THREE.md) §8, [SWITCH](../z121/SWITCH.md) §§1–2 and the cited positive graph and winding dictionary of [EISEN](../z114/EISEN.md) §§5,6,8,10,13. No claim about effective constants.

Scope: First return means no internal O, **not** absence of E. There is deliberate padding away from O. No minimality, not even among first returns. No assertion of a successful window or a proof of ES.

Review: Opus [A](../../data/z126/xreview/REVIEW_SYNC_OPUS.md) `e347627a8` and [B](../../data/z126/xreview/REVIEW_SYNC_OPUSB.md) `4ac2680e4` on `0e4154644`, both ACCEPT-WITH-FIXES. Both checked the synchronization, signs, projections and first-return argument, including arithmetic replays (not numerical tests of the asymptotic construction). The dependency then only available by pin was independently reviewed: see CONTROL §0 and [its §4 audit](../../data/z126/xreview/REVIEW_CONTROL_OPUSB.md) at `0db1d43e3`, also [C](../../data/z126/xreview/REVIEW_CONTROL_OPUSC.md) `f0d349fca` for the price interface. A R1–6, B 1–6 addressed here. We use A's order: choose the Duke loss before the compact, then make the actual center exclusions after the marked list is fixed. No new audit of FREEFORM (14), Duke or these edits.

Triage: NULL (structural supply lemma §§1–3); §5 candidate HEADLINE for the listed odd-winding relaxation only, subject to review. Not a published record claim.

STATUS delta: candidate clause in the existing §1 odd-winding row, if accepted: “For `0<η<ε<1/2` even at prescribed small-window ends, ≥`2^(p^η)` first returns avoiding both internal portals at one odd `ν≪p^ε` depending on the ends; symmetry for matched ends (`notes/z126/SYNC.md` §5, rel. §0 incl. Duke/Siegel; internal repetition allowed).”

|Screen|Application|
|---|---|
|F1 odd squares|The negative midpoint uses the prime-level nontrivial sheet. A formal positive rectangle alone does not give that sheet.|
|F2 numerator eight|The two width-two shears give 4, with no control of even multipliers; no claim at 241 or for 131.|
|F3 composite|Both the transport and the exclusion of a projected intermediate O use primality. The unit three at 4545 does not descend to one ([MIN](MIN.md) §4).|
|F4 restricted|Even symmetric cost one would give only `II₁`, absent at 3361; the windings here need not be one.|

At one prime, this tests the supply premise behind [CORNERS](../z125/CORNERS.md) §§2–3. No inference from local data to a divisor. The point is to separate the **first-return** requirement from the still missing **minimum** requirement. The obvious synchronization by summing distinct costs revisits O. We move the copies to E and protect their long runs individually against a visit back to O.

## 1. Statement and common endpoint

Normalize both positive tapes to start at O with `A=[1,0;2,1]`, `B=[1,−2;0,1]` as in CONTROL §1, using powers, not doubled digits. Write `w(P)` for the total number of switches **internal to the two words** of a directed path P. On a nonempty O return the winding is `w(P)/4`. At a concatenation the only extra switches come from the two boundaries. Star reverses the order of the path, reverses and interchanges the normalized tapes and transposes the relative cell matrix. Color exchange `σ` conjugates the relative chart by `S=[0,−1;1,0]`, interchanging A and B on each normalized tape. It preserves directions and exchanges `O=diag(p,1)` with `E=diag(1,p)`. It commutes with star on cells and words.

**Theorem.** For each `ε>0` and all sufficiently large primes `p≡1 (4)`, put

    I = {(u,s): u,s positive integers, 0<d=4us−p≤c_ε√p}.

For suitable `c_ε>0` there is one odd `j≪_ε p^ε` and a collection of directed paths `H_i:O→M`, `i∈I`, to the same negative midpoint. For **every** `i=(u,s), k=(v,t)` in I the return `H_i H_k*` has winding j, starts with exponents `(u,s)` and finishes with `(t,v)`, with no internal O visit under any retiming. Thus `H_i H_i*` is symmetric. Here k ranges over all I independently of i, so by closure under interchange the finishes are independent. In particular this gives the full divisor set in CORNERS at one j, even restricted to first returns through M.

Take `0<δ<min(ε/3,1/8)` and work at switch and short-connector scale `O_δ(p^δ)` until §3. Use the hierarchy for CONTROL §4 with exponent δ. We may choose a negative midpoint

    M=[−U,z;z,−K],      UK−z²=p,      U,K≡3 (4),       |z|<min(U,K),

with both M and `M′=σM` ordinary and `U,K≪_δ√p`. We need an intermediate step of the **proof** of FREEFORM §12, “Generic negative midpoints”, not just its conclusion on costs. The involution `(U,K,z)↦(K,U,−z)` permutes the list of all negative midpoints, so it suffices to leave fewer than a third exceptional and intersect. First choose the loss α there small enough for both its compact and center discards together to meet that target. Take its compact in the open quadrangle, then a joint compact cutoff `J_*` including these witnesses, their S-images and the arm compacts in CONTROL §4. Take the first sandwich tolerance small enough for both clearances. For the resulting finite center list, remove the small neighborhoods in the Duke argument and take the first marked radius small enough for both that exclusion and the no-rational-limit test of CONTROL §4. Complete the hierarchy and take the threshold on `T=p/d²` large enough for those arms; this fixes `c_ε`. The bounds on U,K follow from the compact witness `(z+i√p)/U` and its transform. Both cells are fixed by star.

By FREEFORM (14) we have fixed connectors `C:M→M′` and `D:M′→M` of `O_δ(p^δ)` letters, and at M a directed loop L of that size going to the opposite signed lift. This is a change of **character-cover sheet**, not a change of M to −M: the relative lift with diagonals 1 mod 4 fixes the indicated negative sign. The lift change rules out the empty path. L has at least one switch on **each** tape: if one word were empty so would be the other by `Y=M X M⁻¹` for the f and original g words X,Y. A pure power on f of length a would force `p|2aK²` or `p|2aU²` by the lower-left or upper-right entry of Y, impossible at this size. Apply the same argument to `M⁻¹` for g. In particular the words of L have fixed first and last letters, and `σL` has the same properties at M′. Enlarge C at both ends by L and `σL` respectively, and D similarly, so both connectors contain both letters on both tapes. Paths are concatenated downstairs; the chosen lifts serve only to obtain the short paths.

## 2. Protecting both long second runs

For each i take `P_i:O→M` from the actual arm (6) of CONTROL §4 for the two prescribed starts, followed by (14) to M and the fixed L. Thus each tape starts `A^u B^b` or `A^s B^c` with the A-run exact. The only runs not known to be `O_δ(p^δ)` letters are these first two on each tape. The total switches are `O_δ(p^δ)`. All final letters on a given tape agree across i by L.

Here the **upper** bounds in the arm construction matter. With `x=2s,y=2u,T=p/d²`, its initial translations satisfy `2b₀=2s/d+T/h+O(1)`, `2c₀=2u/d+O(1)`, `h>2`. Since both prescribed lists have length one, undoing the left S in CONTROL §4 conjugates the original-chart `B^(−l)` to `A^(−l)`, hence to B in the normalized second tape. All mergers are charged to the bounded-digit tail (`O(log T)` letters) and the connectors including L (`≪p^(4ξ) log p` by (14) with `4ξ<δ`). This gives

    b ≤ s/d + p/(4d²) + O_δ(p^δ),      c ≤ u/d + O_δ(p^δ).              (1)

For one-tape prefix W from O, the projected O and E tests are `W₂₁≡0` and `W₂₂≡0` modulo p, respectively, by the row line of `diag(p,1) W`; likewise on the other normalized tape by tape exchange. No projected E is reached on either of those B-runs. On f, after v B letters this would require `4uv≡1 mod p` (bottom-right entry of `A^u B^v`, SWITCH (1)). Thus `dv≡s mod p`. But `0<s<p`, `d≥3` and `(s,d)=(s,p)=1`, so the least positive candidate is at least `(s+p)/d`. This exceeds the displayed main terms of (1) by at least `(p/d)(1−1/(4d))`, uniformly dominating the error since `p/d≫√p`. On the normalized second tape exchange u and s. This projected test does **not** require a paired instant of simultaneous switches.

Consequently in `Q_i=σP_i:E→M′` the initial B-runs can be long, but the only possibly long A-runs, the next runs, are free of projected O on their respective tapes. The same holds in `Q_i*` read backwards from E with tapes exchanged. These A-runs cannot merge past the other end of the piece, because L contains both letters on each tape. More explicitly the second run of P may absorb an initial portion of L, but a B-run cannot absorb all of L; the latter contains A. For a forward copy inside a longer path, start at the **actual** E cell. The projected O test is now vanishing of the first entry of the top row modulo p, since E replaces O in the row-line argument. But `(S W S⁻¹)₁₁=W₂₂`. In the final path the E seam can be inside merged B-runs; only the segment from E is used here. Equivalently, on the whole tape at E the lower-right entry vanishes but the lower-left does not, so after a local word V the new lower-left vanishes iff `V₁₁≡0`. For the reverse test one can also use `rev(W)=J Wᵀ J`, where J exchanges coordinates: the lower-left is unchanged. An O-return word is upper triangular mod p, so a prefix is upper triangular iff its complementary suffix is. Projected visits depend only on the corresponding one-tape prefix; retiming cannot introduce a new one (SWITCH §2).

## 3. Use a copy of every other switch count

Fix one index 0 from I (the row `d=3` is present). Set `a_i=w(P_i)=w(Q_i)`. At M use the loops

    B_i = C Q_0* Q_i D.

The first letters of each loop agree, as do the last. All joins inside have fixed ending and starting names, since the `Q_i` start B on both tapes and end in the fixed letters of `σL`. Hence `w(B_i)=a_i+constant`, independent of i apart from the displayed term.

For each distinct value of `a_i` select one representative. Form `H_i` by following `P_i` by one `B_l` for **each** representative other than that of the value `a_i`, in any order, and finally L. The number of loops is fixed, at most `O_δ(p^δ)`. Thus `w(H_i)` is constant: the variable terms sum to the sum of the distinct values, and all boundary corrections including the empty-loop case are independent of i. The cost is `O_δ(p^(2δ))`. All `H_i H_k*` therefore have the same winding since the middle letter names are fixed too. Each `H_i` ends at the actual downstairs relative matrix M. The common winding is odd: for `k=i`, THREE §8 gives a symmetric odd return through the negative M (`diag(p,1)γ=Y M Yᵀ` has negative diagonals). This proves the required switch and endpoint claims.

Finally any internal O visit would split the return into two nonempty O returns. On each tape it is strictly inside an A-run other than the two exterior runs, since both returns use both letters and start and end A. If the second return starts with powers r,t, then `4rt>p` by positivity at its `(1,1)` cut. Thus at least one such internal A-run has length `>√p/2`. Outside the protected runs in §2 this is impossible: the only other unbounded-scale A-runs are the **exterior** runs, and the sum of all the short portions is `O_δ(p^(2δ))=o(√p)`. On a protected forward run even a projected O is impossible. If some retiming visits O inside a reversed copy on either tape, star that **whole retimed return**. The visit maps to O in a forward copy on the other tape, and the original chosen decomposition after star has that copy starting at E. Its one-tape projected test is independent of the alleged retiming, a contradiction. This excludes every retiming. ∎

## 4. Limit

The construction is deliberately not a mechanism for lowering the winding. The E loops can be discarded if synchronization is not required, and at an unrestricted minimum odd return there can be at most one intervening projected E visit (SWITCH §2). At `p=231961`, offset 27, even the full divisor set misses the two target tests (CONTROL §5); this finite observation does not require the asymptotic theorem at that p. With the full pools the two CORNERS tests are just the classical divisor tests. What needs explanation is selection **at minimum cost**, or payment after a change of window or type, not why a pair of well-chosen starts is available.

## 5. Exponential multiplicity without either internal portal

We can remove **all** the E visits if we give up requiring one cost for the entire pool. This time one can still insist on fixed ends, a common midpoint cell and many choices at one and the same odd winding. The screens in §0 apply unchanged. In particular very high multiplicity here does not select an ES window.

**Theorem.** Fix `0<η<ε<1/2`. For all sufficiently large primes `p≡1 (4)` use I as in §1 with a sufficiently small positive constant depending on both exponents. At **any** `i=(u,s), k=(v,t)` in I there are at least `2^(p^η)` directed returns with starts `(u,s)` and finishes `(t,v)` at one odd winding `ν≪_{ε,η}p^ε`, with **no** internal O **or** E visit even after retiming. The winding may depend on i,k. All go through one M as in §1; take symmetric returns when `i=k`. On **each** tape the words are distinct and prefix-free. Alternatively one can have the same multiplicity and endpoints at a single odd winding for **all** i,k, if E visits are allowed but internal O visits still forbidden.

This is close to the trivial upper bound only in a logarithmic sense: bounded by `C p^ε` winding there are at most `p^{O_C(p^ε)}` pairs (at most `4ν+2` runs, each of length ≤p by SWITCH §1). Plain prefix-freeness at a common winding was already automatic ([SPLICE §8](../z120/SPLICE.md)); unrestricted multiplicity can also be inflated by concatenation at O. The point here is exponential freedom **without even one opportunity to split at a portal** in the first assertion. This does not improve the number of disjoint middles in FREEFORM §11. No priority claim.

**Two short loops.** Choose `0<δ<min(ε/3, ε−η, 1/8)` throughout §§1–3. There are `≫_δ p^(1/2−δ)` different ordinary negative midpoints in that hierarchy: the proof cited in §1 keeps a positive fraction of the matrices, whose count is `h(−4p)` by FREEFORM §12 (two per negative class, half the proper classes negative). Apply the class-number formula and Siegel. For each such N use (14) out from M to N and back; call this loop R. It has `O_δ(p^δ)` letters. Use `N≠M`, so neither tape is empty by the conjugacy relation of §1.

For at least one choice the f words of R and L do not commute. Otherwise all R have f words which are prefixes of the infinite repetition of the f word of L: indeed commute R past an arbitrarily high power of L in the free monoid. The same holds on the other tape, since conjugating the commuting matrices by M gives commuting original g matrices, and each alphabet is free. But the pair of prefix lengths at N would then determine **both words** up to N, hence N itself by the relative matrix formula. There are only `O_δ(p^(2δ))` such pairs, a contradiction. Fix this R. By the same conjugacy argument its other word also does not commute with the corresponding word of L.

The blocks

    Z₀ = L L R L,       Z₁ = L R L L

are loops at M with distinct words on **each** tape by cancellation. Their letter lengths agree tape by tape. On each tape the switch counts agree too: the internal joins use each of `L|L,L|R,R|L` once. The initial and final letters are fixed. Hence in any fixed surrounding words one may concatenate `m=⌈p^η⌉` blocks, chosen independently, without changing either tape's total switch count. Call the resulting block string Z. This costs `O_δ(p^(η+δ))` letters.

**Prescribed ends, no portals.** Choose the paths `P_i` of §2 to end on the same character sheet at M, by choosing the same incoming lift before L in (14). Use

    (P_i Z) (P_k Z)*.

This is directed through M and has fixed switch count, including the seam at M. Its winding is odd: with k=i this is THREE §8, and changing the path to M on the second half from `P_i Z` to `P_k Z` does not change the sheet. Indeed two paths to the same signed lift differ by a loop of trivial character, and star preserves triviality of the character (it reverses and interchanges the tapes; for loops this follows also from Fricke acting on the two diagonal residues mod p by interchange and inversion, with the same quadratic character). Thus EISEN (5) gives the same parity. When k=i it is symmetric. Each tape reads all m binary choices injectively at fixed positions. These words have equal lengths on each tape, hence are prefix-free even without SPLICE.

No O visit is possible: all non-exterior A-runs together have `O_δ(p^(η+δ))=o(√p)` letters and §3 applies. For E use the other letter. Any internal E visit splits off a leg from E to O. Both normalized words of this leg start B and contain A, by the portal rules of SWITCH §2. Follow it by its star to obtain an E return; after color exchange this is an O return **with the same initial powers** since both tapes changed letters. Thus the product of the two starting B powers of that leg exceeds `p/4`. But except the second runs of the two end arms, all B-runs together have `o(√p)` letters. On the second runs an E visit is excluded by (1), including for the final arm by starring the entire return. In that last argument E is fixed under star just as O is. This proves exclusion under all retimings.

**Common cost if E is allowed.** Use instead `(H_i Z)(H_k Z)*` with the synchronized halves of §3. They have fixed end letters and a common switch count. For k=i the sign is again odd, so it is odd at every pair by equality of the switch counts. The new short portions cost in aggregate `O_δ(p^(2δ)+p^(η+δ))=o(√p)` and the old protected runs are unchanged. Thus the proof of no internal O in §3 still works. For each fixed i,k we again have `2^m` different words of equal length on each tape. ∎
