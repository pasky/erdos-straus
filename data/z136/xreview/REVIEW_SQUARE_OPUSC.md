# REVIEW_SQUARE_OPUSC — hostile cross-lab review of `notes/z136/SQUARE.md` at `7a1dec541`

Reviewer: Claude Opus (cross-lab for Astra-authored work), session z136-rsquarec. Object: `git show 7a1dec541:notes/z136/SQUARE.md`.
`git diff fe0055107..7a1dec541` restricted to the lane note, scripts and data touches **only** `notes/z136/SQUARE.md`. There
are no lane scripts or data in that range.

**Verdict: ACCEPT-WITH-FIXES** for §§5–6, and for the new §0 lines that describe them. Every mathematical step of §§5–6
I checked holds. The required fixes concern form, scope, wording and one overselling passage (the "Actual transfer"). I
found no CLAIMED proof and no major flaw. ES stays open, and the note says so.

Triage: **BARRIER-SCOPED** for §§1–4, as the note says. For §§5–6 the right class is **NULL** (a partial supply at a
prescribed p, not a record; cf. RECUR's own triage). STATUS delta: none. I agree.

## 1. Coverage

**Checked by hand, line by line:**
* §5 in full:
  * the GRH input and the partial-summation masses;
  * the near-uniformity and the repetition bound;
  * property 1 (growth/Markov, the deletion union bound);
  * property 2 (characters of order ≤D, rank ω(b), the union over b);
  * the E-set lemma (word length, symmetry, subadditivity, the coset-averaging contradiction);
  * the density phase and the contraction phase;
  * the step budget n+2m≤J;
  * the deletion-robust version via sublists.
* §6 in full:
  * the definitions of Q and B;
  * (14) and the sizes E≤T^(1−α)/4 and a<s;
  * all three bullets, including (15), the example, the identity, `den(pCx₀/a)=E/gcd(E,C²)` and (16);
  * the valuation statements for h and j;
  * the "Actual transfer";
  * the projection paragraph (R, x, 16m|x, the symbols, the D=m+16 remark);
  * the supply proof: the CRT lifts, the M-class count, the pools, the GRH counts, the F range, the differencing sketch,
    and the Erdős–Turán bookkeeping with the exponents α, γ, β.
* §0 lines for §§5–6. I also hand-checked the new §1 identity (5), `rR=4H²+Gj²`, and its inequality, since the commit
  touches them. I checked the chain j=4Hd−nRv, Gdj=H(VR−1), (4), mr=Gv(nv+Vj), rd=H(nv+Vj), and (5) with its upper
  bound. All are correct.

**Replayed** (`mktemp -d`, uv, `ulimit -v 2000000`, `timeout 45`, one process each):
* **A. Toy rows of (14) for the valuation algebra of §6.** p=1000000000000241≡1 (8), alphabet {15361} (≡1 mod 1024,
  positive at p). t=Pk≡−1 mod 1024, (t/p)=−1, M the least integer >p/t with tM≡p+16 mod 1024, keeping rows with
  a=4E<s; the T^(−α) window is not imposed. On 308 rows:
  * s≡−1 mod 1024 and (s/p)=−1 on every row;
  * the identity `4/p=1/(pC)+1/x₀+a/(pCx₀)` holds exactly;
  * `den(pCx₀/a)=E/gcd(E,C²)`;
  * x₀=(p+m)/4=mC−a;
  * R=E(m+16)<p, 4x=m(s+E) and 16m|x.

  There were 0 failures. No row paid (D=1 never occurred), as expected for large E.
* **B. The (15) lifts.** For h∈{5,7,15,25,35}, each d, and constructed t≡−1 (1024), t≡h−d (h³), E≡1 (64), E≡h² (h³):
  600 rows, 0 failures of ν_r(C)=ν_r(x₀)=ν_r(h), ν_r(E)=2ν_r(h), r∤D, and the denominator formula.
* **C. A small-J sanity run of (13)** with random primes ≡1 mod 1024 in [10⁷,10⁸]:
  * J=14, Y=2^10.5≈1448: 3 odd moduli fail (857, 1277, 1439);
  * J=16, Y=4096: 2 fail;
  * deleting 1 or 2 primes gives 65–561 failures.

  This is consistent with a purely asymptotic statement, since the union bound needs exp(−c′J)·Y→0. It is **not**
  evidence for or against (13) at any finite p. Note the regime: J=(3−ε)w/log w is about 9 at p=10¹⁰⁰.

**Not checked:**
* §§2–4 beyond what §6 cites (Opus A covered the older §§0–4);
* §1.1, which is conditional on HU;
* the analytic inputs themselves: GRH, the GRH prime-character estimate, BT, Shiu, and the k-th derivative/van der
  Corput estimates as theorems;
* any numerical instance of §5/§6 at an actual T^(−α) window. That is infeasible: the statements are asymptotic in
  w=log log p.

## 2. §5 (the simultaneous alphabet): substance

* **Correct.**
  * The prime implementation needs modulus bU·p and primes R∈[L¹²,L²⁴]. The GRH error √R·log²(pbUR)≈L⁸ is below the
    main term L¹²/(φ(b)·log L), since φ(b)≤Y=L^o(1). Partial summation gives class mass (log 2)/(2φ(bU))+O(L⁻⁴). Hence
    the relative class probability is (1+O(Y L⁻⁴))/φ(b), and the (1+o(1))ⁿ factors are harmless (n=O(w)).
  * In property 1, averaging gives E|A∩Ax|=|A|²/g<c|A|, and Markov gives ≤2c/η. Growth (2−η)^((1−5ε/8)J−O(1)) beats
    g≤2^((1−ε)J) under the stated choice of η. The union over ≤2^J bad-step patterns, ≤J^D deletions and ≤Y moduli is
    beaten for c≪_ε 1, chosen before J→∞.
  * Property 2: a proper subgroup of index ≤D lies in the kernel of a nontrivial character of order ≤D. There are at
    most D^(1+ω(b))=exp(o(J)) such characters, as ω(b)≪J/log J. The total is Y·exp(o(J))·2^(−n)=2^(−εJ/2+o(J)). The
    stabilizer-enlargement argument uses at most D−1 positions.
  * The E-lemma:
    * E is symmetric, since |Ax⁻¹∖A|=|Ax∖A|;
    * |E|≥cg forces index(H)≤D;
    * a shortest word path gives length <3/c via disjoint E-translates;
    * subadditivity gives |Ah∖A|≤3c²g/8;
    * the reserved quotient-covering products force density ≥c in **every** H-coset;
    * coset-wise averaging gives mean |Ah∖A|≥c|G∖A|≥c²g. That is a genuine contradiction.
  * Phase 3: at most ⌈1/γ⌉ steps outside E. Phase 4: the expected complement contracts by ≤2c. The step budget
    ⌊(1−ε/2)J⌋+2⌊εJ/4⌋≤J holds.
  * Deletions: there are C(J,c_εJ)=exp(O(c_ε log(1/c_ε))J) sublists against exp(−c′_{ε/2}J′), with cutoff
    2^((1−ε/2)(1−c_ε)J)≥Y. Sound.
* **Size bookkeeping.** P≤L^(24J)=exp(O(w²/log w)). This is p^o(1) and T^o(1), but **not** L^o(1). The note only uses
  P=T^o(1) (correct), while τ(P)=2^J=L^o(1). Fine, but see fix F7.
* **Comparison with (7).** J=(3−ε)w/log w against the a.a.-p cutoff (3+ε)w/log w (with K₀≥24) is a meaningful and
  honest comparison: the alphabet sits just under the *necessary* y-smooth divisor budget of a paid label, and the note
  disclaims attainability. Good.
* **Novelty.** This is a simultaneous-modulus, deletion-robust variant of the Erdős–Rényi (1965) subset-product covering
  of random elements. The method is standard; the uniformity bookkeeping is the content. Cite it (F6). No priority claim
  is made.
* **Is GRH needed?** As implemented, yes: polylogarithmic primes with a prescribed Legendre symbol at p are out of
  unconditional reach. The sign condition on the letters **is** needed, so that (s/p)=−1 for every d|P, which F1
  requires. Under the repository convention the "PROVED rel. Lean-checked Dirichlet GRH (unrefereed)" label is
  admissible.

## 3. §6 (projection with a square charged once): substance

* **(14) arithmetic.** 16E=t(M−p/t)≤4T^(1−α) gives E≤T^(1−α)/4 and a=4E<T/P≤s. gcd(t,E) divides p, so it is 1. E is
  odd. M≡−(p+16) mod 1024 forces m≡−1 (8), so p+m≡0 (4) (replayed). d≡1 (1024) gives s≡−1 (1024), C≡0 (256), hence
  q⁴=16|C for the §0 repeated-2 exit. (t/p)=−1 and (d/p)=1 give (s/p)=(p/s)=−1, matching F1.
* **Bullet 1.** b|B(E) odd and coprime to t; (13) gives d≡−t (b), so b|(t+d)/d=4C and b|C. B(E)|C ⇔ E|C². 4|C², so
  4E|C², and a′=a=4E pays at the first representative. Correct.
* **Bullet 2 / (15).**
  * The lifts (t,E)≡(h−d,h²) mod h³ give h∥(t+d) and h²∥E. This holds for composite h because it holds prime by prime.
  * (t,E)≡(d,j) mod j³ gives (j,t+d)=1 and j∥E.
  * U, Q, h³ and j³ are pairwise coprime, so the classes are consistent.
* **Example.** The exponent of each odd r≤Y in Q exceeds log_r(Y²), so E≡b²·unit (mod Q) gives E_{≤Y}=b² exactly. The
  identity follows from x₀+a=mC alone.
  * For `den(pCx₀/a)=E/gcd(E,C²)`: (E,m)=1 and (E,p)=1. For r|E, min(ν_r E, ν_r C+ν_r x₀)=min(ν_r E, 2ν_r C) in both
    cases ν_r C<ν_r E and ν_r C≥ν_r E. 2⁸|C clears the 4.
  * (16) uses b≥Y^(1−ε). h∥C, h∥x₀ (ν_r(mC)<ν_r(4E)), (h,D)=1, (j,Cx₀)=1 and j∥D are all correct (replayed).
* **Projection.** p+R=m(s+E). s+E≡0 (64) gives 16m|x, and R≪pPT^(−α)+T^(1−α)<p. The "two copies of 2, reserve m/4" is
  RECUR's B(J)q²=16m with J≡−4 mod m+16 (modular m/4; m is odd). The pay is modulo m+16, not R, for E>1, as stated.
* **Supply proof.**
  * A=UQ(hj)³≤T^(4γ), since log Q=O(Y log Y)=L^o(1).
  * One t-class and one M-class modulo A: E is fixed modulo A/16=64Q(hj)³, so 16E is fixed modulo A.
  * The target arc has length T^(−α)/A.
  * Pools: ur with u≤Z^(1/4) and r>Z^(3/4) the unique large prime. GRH modulo Ap: main ≍Z^(3/4)/(φ(A)L) against error
    Z^(1/2)L². Complete blocks need A≤Z^.02. Pool sizes ≫Z/A.
  * F range: F≥Z needs p≫AT²/P (δ₂<1/2 suffices), and F≤p≤Z^(2.05/δ₁).
  * The differencing sketch is the standard k-th derivative test for B/y, all of whose derivatives have constant sign.
    The step bookkeeping (shifts in [Z^.25,Z^.5], F→Fj/Z, entry into [Z^.5,Z^1.5] after O_{δ₁}(1) steps) is right.
  * Erdős–Turán: main N₀T^(−α)/A≥T^(1−α−12γ−o(1))≥T^(1−2α). The errors N₀T^(−4α) and Z²T^(−β)log T are smaller by a
    power when α<β/10 and γ=α/100. Multiplicity is ≤τ(t).
  * Correct.
* **The "Actual transfer" is a re-prescription, not a transfer** (the main critique of substance).
  * The receiving rows are the generic (15) supply with h′ in place of h. Nothing of the old row is used except the
    integer h′, and **any** h′≤T^γ coprime to PQU could be prescribed equally well.
  * In particular the old valuation is not carried over. If r³∥E_old and r∥C_old, then D_old has r¹, and "transferring"
    h′=r yields r²∥E_new: the old r³ is not reproduced.
  * The old h is dropped (j′=1). It could be kept as h·h′, since (h,D)=1 and the product is ≤T^γ, but nothing is gained
    by that either, because E_new is a fresh integer of size up to T^(1−α) with an uncontrolled residual D_new.
  * There is no monotone quantity. Typical D have a prime >T^γ, since the T^γ-smooth proportion is about ρ(1/γ). In the
    typical case even the re-prescription is blocked.
  * The note's own caveats ("does not keep the numerical old slots", "need not decrease") are true but understated.
    "This moves the prime factors of the **reduced** denominator, not merely the designated atoms of the initial
    congruences" is misleading: in the new row h′ *is* a designated atom of the initial congruences.
  * The §0 Result ("can be transferred at full valuations to both new integral slots") invites a reader to infer an
    iterative descent that does not exist.
* **The gap paragraph** is accurate. The claim "ES remains open" is right, and no proof is claimed.

## 4. Required fixes (by location)

* **F1 (§0, form).** §0 now has two "Result:" and two "Label:" lines but a single Scope line, which covers only §§1–4.
  Either merge, or label them explicitly "Result (§§1–4)" and "Result (§§5–6)". Add a **Scope (§§5–6)** line along
  these lines: "At each sufficiently large prescribed p≡1 (8), asymptotic in log log p; rel. Lean-checked Dirichlet GRH;
  supply of rows (14)/(15) and absorption of prescribed small squares only; no payment, no control of the large prime
  part of E or of D, no iteration; no ES conclusion."
* **F2 (§0 Result §§5–6).**
  * "a smaller alphabet": say "smaller than RECUR §§1,4's P (τ(P)=2^J=L^o(1), just under the a.a.-p necessary budget
    (7))".
  * "On less restricted projections a divisor h of the old residual denominator can be transferred…": replace with "any
    prescribed h≤T^γ coprime to PQU, e.g. a divisor of an observed residual D, can be imposed as h²∥E, h∥C on a fresh
    ≥T^(1−2α) family; this uses nothing of the old row and has no descent".
* **F3 (§6 "Actual transfer").**
  * Retitle the passage (e.g. "Re-prescription of an observed residual divisor").
  * Delete or rewrite "This moves the prime factors of the reduced denominator, not merely the designated atoms…".
  * State explicitly that the new valuation is 2ν(h′) in E′ (not the old ν(E)), that the old h is dropped (or may be
    kept as hh′), and that the typical D has a prime >T^γ, so the case covered is atypical.
* **F4 (§0 Label for §§5–6).** "transfer not formalized" collides with the §6 "transfer". Use STATUS's wording:
  "deduction not formalized".
* **F5 (§0 Review).** Record this review (`data/z136/xreview/REVIEW_SQUARE_OPUSC.md`) as covering §§5–6, the new §0
  lines and the §1 identity (5) with its bound. §1.1 and the revised §§2–4 are still not covered by this file.
* **F6 (§5, form).** Cite Erdős–Rényi (1965, *Probabilistic methods in group theory*) as the single-group prototype.
  State that the novelty claimed (none for priority) is only the simultaneous, deletion-robust uniformity.
* **F7 (§5/§6, precision).** Say "P=exp(O(w²/log w))=T^o(1) (not L^o(1)); τ(P)=2^J=L^o(1)", so that no reader applies
  L^o(1) to P itself.

**Optional (O):**
* **O1.** In the proof of (17), replace the hand-rolled differencing sketch by a citation of the k-th derivative test
  (e.g. Graham–Kolesnik Thm 2.8) applied to f(y)=B/y, with |f^(k)|≍F Z^(−k). This is the same argument, but it is a
  checkable reference.
* **O2 (§6 last bullet).** "the reciprocal identity uses 4C−s=1": the identity itself only needs x₀=(p+m)/4. 4C−s=1 is
  used for x₀=mC−a.

## 5. Falsifiers, labels and scope

* **F1.** Negative symbol on every s holds, and all letters are positive at p. **F2:** no 8-divisibility is inferred.
  **F3:** primality of p is used for gcd(t,E)=1 and the symbols. **F4:** no universal type is claimed. No conflict.
* **Labels.** §5's combinatorics is elementary PROVED (confirmed). The prime implementation and §6 are PROVED rel.
  Lean-checked Dirichlet GRH (unrefereed), consistent with the repository convention in STATUS. The other listed inputs
  (Mertens, reciprocity, divisor bound, vdC, second-derivative test, Erdős–Turán) are the ones actually used.
* **Scope.** Nothing in §§5–6 asserts payment, a supply at all large primes, or an almost-all result for ES. The headline
  danger is only the wording of the "transfer" (F2, F3).
