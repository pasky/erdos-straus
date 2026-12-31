# Hostile cross-lab review: z136 WEAVE at `949f7d96b` (Opus, lane B)

Target: `notes/z136/WEAVE.md` at `949f7d96b` (Astra author). Focus: the diff `069f34234..949f7d96b`, i.e. the new §0,
the §1 and §3 wording changes, the new §5.1 (prime-R rational separation and the integral ω≤2 threshold), §6 (lattice
maximal-minor criterion, the n=4 sharpness example, the four-root incidence identity) and §7 (BANK restrictions).
`fe0055107..949f7d96b` touches only the note: no lane scripts or data exist to replay.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in the new material. The fixes are about form and
precision (one orientation condition is left implicit). No CLAIMED proof of ES is made or implied, and the note scopes
itself correctly ("Neither supplies a payment at an arbitrary prime").

**Triage:** I agree with METHOD-CX / BARRIER-SCOPED and with STATUS delta none. At most one merged FRONTIER §6 line (the
pairs-vs-paths separation, now down to prime R for rational roots). §6's positive criterion is a sufficient condition for
a method, not an ES result.

## 1. Checked by hand, line by line

**§5.1 ¶1 (integral roots need ω(R)≥3): correct.**
* Normalize the roots by r_1, so ε_i=r_i/r_1 is an involution.
* With Σb_i=0, the set O of odd-multiplicity indices has even size. Modulo ±1 there are at most two classes, so each class
  meets O evenly.
* If no two roots are globally opposite, each class has a single ε and the product is +1. So a minus product forces some
  r_i≡−r_j.
* For integral roots, B(r_i/r_j)=r_ir_j/g² divides lcm(r_i,r_j), which divides Z because r_i, r_j | Z.
* The argument holds for any Z (not only squarefree budgets) and any exponents.

**§5.1 construction (prime R, n≡2 (4), n≥10, ε_i=σ_i): correct.**
* The new tags have weights (+1,−1,−1,+1) at (odd i, odd k, even j, even l). Their total weight and alternating weight
  are both zero. So T, the residues r_i≡−Tε_i and P are unchanged, and ∏ε_i=(−1)^{n/2}=−1.
* F_* stays a fixed positive rational.
* Word equations:
  * The 3-exponent gives Σd_i+2(n−1)e=0.
  * Each tag gives f_S+Σα_{S,i}(d_i+2e)=0.
  * The single sign rule is e+Σ_{even}d_i odd.
* **Payment step.**
  * |e|=1 is impossible by size, so e=0.
  * The sign rule and Σd=0 put an odd d in each parity.
  * The pair tags force d=c·σ on the support, with equal counts in each parity.
  * If some entry is zero, there is a zero in each parity. Then a new tag on (nonzero odd, zero odd, nonzero even,
    zero even) gives f_S=−2c, impossible.
  * Hence d=±σ, and the switches decide hit or miss.
* **Root families.**
  * At e=0, odd digits are known from J, and each even d_i is recovered through a balanced pair with an odd d_j.
  * At |e|=1 the deficit argument is unchanged.
  * Squarefreeness of Z with B(J)B(r)|Z makes supp J and supp r disjoint. So each digit is either −ν(J) (odd) or
    2ν(r) (even); I checked that this is the actual mechanism.
* **Order and credit.**
  * The extra tags are chosen before the adjustable pairs.
  * Any tag touching n is reversed to weight +1 at n, so r_n>1 still follows from the g-part.
  * The adjustable-pair domination order works: for odd i the even-index tag i+1 is upstairs, for even i the odd-index
    tag i−1 is upstairs. I re-derived both from τ=σ_i and δ.
  * Switches avoid n (this needs n≥7, hence n≥10), so B(r_n)V|N.
* Run count (n−2)/4 is correct.
* "Every adjacent edge has residue −1": correct.
* Matching three-index tables and the deletion are unaffected. ω(R) enters §4 only through 4^{ω(R)}; Dirichlet is
  correctly added to the label.

**§6 lattice criterion: correct.**
* Q=BB_I^{-1} has entries in {0,±1} by Cramer, all nonzero maximal minors ±1, and [Λ′:Λ]=h.
* The conformal {0,±1} decomposition comes from integral vertices of {z : 0≤s_l(Qz)_l≤1}. The polytope is bounded
  because the I-rows give the identity.
* Partial sums bundle the pieces into groups in Λ of length ≤h (pigeonhole in Λ′/Λ). The remainder lies in Λ.
* ℓ1-minimality plus x↦x−2G (same sign because the image is 2-torsion) forces disjoint supports, so |x_l|≤h and hc_l≤d_l
  pays.
* The proof works for any hom from Λ to an elementary abelian 2-group, so every class of Λ/2Λ has a representative with
  ‖·‖∞≤h. Priority: this is a variant of standard unimodular/circuit (conformal) decomposition. The note makes no
  priority claim, which is fine.

**§6 n=4 example: correct.**
* Singleton classes give all four d odd at e=0.
* On X the tags {1,2},{1,3} force (+−−+). On Y the extra {1,4} kills every split.
* There are no globally opposite pairs, and families of size >1 occur only at J=M. So no (2) works.
* Matrix rows as stated.

**§6 four-root identity: correct.** f⁴−f²≥0 with equality iff |f|≤1. The expansion needs exactly the joint ≤4-index
tables.

**§7 restrictions: logic correct given BANK.**
* Discarding t | ap^u±b′ is negligible: T^{3/4}·polylog against ≫T^{.9}/log T.
* (5): u<0 by inversion; u=0 via a+b′<t.
* Bullet 1: the residual cost is ≤4^bW^{2b}<T^{3/4} with |u|≤2b≤8.
* Bullet 2: b=4, cost 4^4W^8<T^{3/4} at W≤T^{1/12}. The 2-adic argument gives j=0 for odd W.
* Bullet 3: decomposition inside supp⊂pF with d=1 there forces h=c=1 and |i|≤1. Then (5) applies.
* Against BANK text:
  * h of §4 and the last t_j of §5 are indeed the last-chosen primes, at scales exp(AD) and exp(A′D).
  * V is the first bank (2n) in §4 and a list (4n) in §5, in [Y,2Y], Y=L^100.
  * log F≤(400+o(1))D, so A,A′>10000 gives F≤T^{1/12}.
  * m<T^{.1}: in §4 from exp(600D)<X^{.1}; in §5 from A′ large relative to C₀′.
  * v∥N costs one class mod v² per v, which is negligible.

## 2. Replays

All run in `mktemp -d` scratch `/tmp/weave_opusb.yCYM`, one process each, under `ulimit -v ≤3e6` and `timeout ≤170 s`
(each finished in ≤25 s). The scripts are not committed, per the task.

1. **§5.1 planted alphabet, n=10, prime R** (534 tags: 25 balanced pairs, 100 four-sets, S₀ through n−2, 8 switches,
   400 signed tags).
   * Payments (|digits|≤1, e∈{−1,0,1}): hit gives exactly ±σ; miss gives none.
   * Root families (|digits|≤2, all J): hit has 602 words in 584 families, miss 390 in 372. The only multi-word families
     are J=M and J=1/M, each with exactly 10 words.
2. **§3 ω=3 version, n=8** (classes {1},{3,5,7},{2},{4,6,8}). Payments: hit gives only ±σ, miss none. This is a sanity
   check of the unchanged base.
3. **§6 example.**
   * X maximal minors |·|∈{0,1}. Y has {0:6, 1:28, 2:1}, so "even one" minor of 2 is literally accurate.
   * Payments: X gives ±(+−−+), Y none.
   * A lattice search over coefficient box 3 for a minus vector with |x|≤1: X finds ±(1,−1,−1), Y none.
4. **§6 theorem stress test.**
   * 856 random integer B (m≤3, rows≤m+3, entries in [−2,2]) with all nonzero maximal minors of one absolute value h
     (h∈{1,…,8}).
   * Each class of Λ/2Λ was checked for a representative with ‖x‖∞≤h, by exhaustive search over x∈[−h,h]^rows.
   * 0 failures.

Not replayed:
* the §4 analytic deletion bounds;
* any actual prime instantiation;
* the rational order chain numerically;
* the integral TOLL lock;
* BANK's internal estimates.

## 3. Required fixes (by location)

1. **§0 Result.** It covers only §§2–5. Add one clause each for §6 (at a given prime, a mixed-sign lattice whose
   nonzero maximal minors are all ±h with hc_l≤d_l pays and gives ES(p); this is sharp against allowing one minor of 2)
   and §7 (at BANK's label, every payment splits the unplanted cofactor and every (4)-lattice has codimension ≥|V|+1).
   At present a reader of §0 alone misses the only positive pointwise criterion in the note.
2. **§3.1 rational order and §3 "P=V/U>1".**
   * The stated condition `g_n>∏_{i<n}g_i` does not by itself give P>1. On a hit P=g_n·∏q_{S+}/(∏_{i<n}g_i·∏q_{S−}),
     where S± are the four switches with alternating sum ±1.
   * If P<1, the inversion puts ∏_{i<n}g_i into V, and B(r_n)V|N fails.
   * Fix: require g_n>∏_{i<n}g_i·∏_{switches}q_S, or simply "and P>1". g_n is chosen after the switches, so this is
     free. The same fix applies to §5.1.
3. **§5.1 ¶1 scope.** State the result as proved: for integral roots at ω(R)≤2, *any* globally negative product of
   ratios at one reserve contains a paying opposite pair (2), on any Z. So "three components are minimal" refers to the
   hit-row noncompression, not to the miss row.
4. **§5.1.** Say why S₀ is truncated at n−2. It looks harmless (S₀ is balanced either way); a reader will wonder whether
   it matters for the order proof or the credit.
5. **§7 notation.** h names both the §6 minor ("bounded by h") and BANK §4's prime ("h of §4"), within the same section.
   Rename one, e.g. call the minor η.
6. **§0 Review line.** Update it to cite the cross-lab reviews once both exist. The label PROVED should read "cross-review
   owed" until then (AGENTS §3).

Optional:
* §6 could note that the conclusion holds for every class of Λ/2Λ, not only the minus class. This is what makes §7
  bullet 3 work.
* §6 could cite the standard circuit/conformal decomposition as known.

## 4. Coverage

* **Fully checked by hand:** §0 against the body; §5.1 entirely; §6 entirely; §7's (5) and the three bullets; the §1/§3
  wording changes.
* **Spot-checked against BANK §§1,4,5:** §7 "Choice of t".
* **Not re-audited:** the unchanged §§2–5 base (compression, ω=3 integral construction, §4 Siegel–Walfisz/deletion
  arithmetic, TOLL lock); VEER's payment ⇒ ES(p); BANK's own proofs and inputs (Gallagher (G1), Landau–Page).
* No Lean and no priority search.
