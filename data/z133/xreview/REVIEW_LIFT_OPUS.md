# Hostile cross-lab review: z133 LIFT (`notes/z133/LIFT.md` at `ef3137207`)

Reviewer: Opus 5.5 (Claude), independent of the Astra author. Read via `git show ef3137207:notes/z133/LIFT.md`;
diff `64dabdfcc..ef3137207` touches only `notes/z133/LIFT.md` (no scripts and no data; two commits `6aabfc5c9`, `ef3137207`).
I compared it with the sibling note `notes/z133/TWODIC.md` at `5465c335e`.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §§1–4. All the required fixes are about form, scope and
cross-reference. **Triage: METHOD-CX** (bounded-depth arithmetic-section tests), with a FRONTIER §6 line merged with TWODIC's
(same root cause). STATUS delta none, as proposed. **No ES claim and no CLAIMED proof.** Nothing here touches pointwise ES.

## 1. What I checked, line by line

### §1 seed (2): checked by hand and replayed
* The congruences work. Odd C with `pC≡3 (8)` fixes g mod 8m, and `g≡3 (4)`. For m=8 we have `g≡7 (8)`, so `(2/g)=1`.
  Hence `(−pC/g)=(−1/g)(p/g)(m/g)=−(p/g)`, so the requirement is `(p/g)=−1`. By reciprocity this is a condition on g mod p,
  compatible by CRT. `gcd(E,g−1)=2`, so E-th powers are exactly the squares. Dirichlet mod 8g gives b. All correct.
* Identity: `1/x+1/(pC)+b^E/(pCx)=(pC+b^E+x)/(pCx)=(g+1)x/(pCx)=mC/(pC)=m/p`. ✓
* 2-adic: by LTE `v₂(b^E−1)=N+2`, so `pC+b^E≡4 (8)` and `v₂(x)=2`. ✓ Also `v₂(pC±1)∈{2,1}`, and every
  difference from {r,s,R,S} to {0,1,w} has valuation −2. ✓
* Test (1) is the right encoding. For rational t≠0,1 the disjunction is equivalent to `v_q(t)≤0`. Its only failure is
  `(v_b(t₃),v_b(1−t₃))=(E,0)`, and `b∤x` because `b∤pC`. ✓ `S−w=1−t₃`, `R−s=1−t₂`. ✓
* **Replay** (`mktemp -d`, uv, `ulimit -v 1e6`, `timeout 45`, one process, under 1 s): I used exact Fractions with these
  parameter sets:

  | (m,p,N) | (C,g,b) |
  |---|---|
  | (4,13,5) | (15,59,83) |
  | (4,17,5) | (27,107,659) |
  | (4,73,13) | (27,107,4643) |
  | (8,131,5) | (33,263,5347) |
  | (8,241,5) | (75,599,40819) |
  | (8,131,13) | (33,263,5059) |

  For every set, the following hold:
  * `t₁+t₂+t₃=w` and `0<r<s<w<1`, and the 7 marks are distinct;
  * `v₂(t)=(−2,0,−2)`;
  * the maximum `|v₂|` of the differences is 2 (m=4) or 3 (m=8), far below `ceil(log₂ 4p⁸)`;
  * the unique (1)-failure is t₃ at b, with `(E,0)`.

  Screen F2 is therefore confirmed concretely: seeds exist at 8/131 and 8/241. The same run also confirmed
  `h_j=v₂(b^j−1)=1,3,1,4,1,3,1,5` for b∈{3,11,19,43}, `v₂(b²−1)=3`, `A₂+B₂=5`, `A₃+B₃=9` and `binom(16,2)=120≡0 (8)`.

### §2 quotient `F_d`, `M_d`
* `F=⟨a⟩*H` with H free of rank 5, so `I^ab≅ℤ₂[[H]]` is free cyclic. Modulo `Γ_{d+1}` the iterated differences
  `(h₁−1)…(h_k−1)a` lie in `Γ_{k+1}`, so they die for k≥d. ✓
* The reverse map into `B_add⋊H` proves independence. Under it, the j-th commutators have unipotent part of degree ≥j and
  additive part of degree ≥j−1. The rank is `∑_{k<d}5^k`.
* Hand count at d=3: the free-Lie words containing a number 70−40=30 in degree 3, of which 25 have one a. That is 25 plus
  5 brackets `[a,[h,a]]`, consistent with `M₃` of rank 1+5+25 and with `C′` of rank 5 in §4. ✓
* At d=2, `[I,I]⊂Γ₃`, so `F₂=F/Γ₃`. ✓
* The point-push image is IA, and `[A_i,A_j]⊂A_{i+j}` gives `Γ_kF→A_k`. Hence `F/Γ₃` gives `Δ/Γ₄Δ` and `F/Γ₄` gives
  `Δ/Γ₅Δ`. ✓ The same argument appears in TWODIC §3.
* The ramification set includes bad reduction and the collisions of the basepoint S₀. ✓
* The orientation and sign of the new `S−w` class is immaterial, because one can replace ξ by −ξ. I mention this only
  because a wrong sign would give `v_b(1−t₃)=−E` and break (1).

### §3 interpolation lemma (the local PT lattice and global interpolation step)
* The Poitou–Tate criterion is correct: the T-tuple extends with free data at U if and only if its functional vanishes on
  `ker(res_U)⊂H¹(G_{T∪U},V)`. Local duality and the extension of characters supply the U-data.
* Descent of such dual classes to `G_T` is correct, and so is the co-finitely-generated (Artinian) argument. One finite U
  achieves the intersection over **all** q≡3 (8) outside T.
* Chebotarev density in the clopen set `χ₂⁻¹(3+8ℤ₂)`, which contains Frobenius at b because χ₂(σ)=b. ✓
* The closedness step holds:
  * f has finite image;
  * on `V/V₀` the triangular `g−1` has diagonal `χ(g)^{1−j}−1≠0`, so the preimages have bounded order;
  * V₀ is g-fixed, so finitely many representatives suffice;
  * pigeonhole and local constancy pass the relation to σ.
* Tame relation `(σ−N_b(τ))f(τ)=0`. On the dual piece of weight j it acts by the scalar `b^{1−j}−b=b^{1−j}(1−b^j)`,
  valuation `h_j`. Triangular descent then gives `2^{B_d}f(τ)=0`, and together with `f(σ)=0` this kills the local
  restriction **as a cocycle**. ✓
* The pro-2 factorization at b holds because the closure of `⟨b⟩` in `ℤ₂^×` is pro-2 and the values are 2-primary. ✓
* Application. The layer obstructions lie in `H²(ℚ_b,ℤ₂(j))`, which is dual to `H⁰(D(1−j))` of order `2^{h_{j−1}}`.
  They are linear because M is abelian. This gives `A_d=∑_{j<d}h_j` and valuation exactly `2^N` at b. d=2 gives N=5, E=32. ✓
* The bound agrees with TWODIC's (`C₂=4=B₂`). LIFT's `B_d=∑h_j` organisation is cleaner than TWODIC's `B′+B″`.

### §4 nonlinear stage, compared with TWODIC §4
* `J` has class ≤2, and `C′=[J,J]` is the saturated ℤ₂-span of the Hall elements `[a,[h,a]]`. It is central in `F/Γ₄`, and
  as a submodule of `Γ₃/Γ₄`, where Galois acts by the scalar `χ³`, it is a sum of copies of `ℤ₂(3)`. ✓
* The power formula `(xy)^n=x^ny^n[y,x]^{binom(n,2)}` in class 2 gives the stated `O(nα)`. The commutator term is a
  2-cocycle (difference of the n=2 factor set and 2·O(α)). ✓
* Local vanishing:
  * at `T∖{b}`, from local coboundaries;
  * at b and at U, `H²(ℚ_v,ℤ₂(3))` is dual to `H⁰(D(−2))`, of order `2^{v₂(v²−1)}=8` for v≡3 (8), so
    `16O(α)+120(…)` dies. ✓
* N≥13 follows from `N−4≥A₃+B₃=9`. ✓
* Odd-weight fact. `G_{2,∞}(2)` is generated by c and by γ with χ₂(γ)=5. They separate `√−1` and `√2`: c moves only
  `√−1` and γ moves only `√2`, so Frattini applies. `f(c)=0` because c acts trivially on `D(1−j)` for odd j. Then
  `5^{1−j}−1≠0` makes f(γ) a coboundary, and the coboundary does not disturb c. Hence the kernel at `P∖{2}` is zero.
  * Ш² injectivity follows by limits: kernels commute with lim and colim. ✓
  * Surjectivity at 2: the functional at 2 must vanish on the zero kernel. ✓
  * This proof is shorter than and **independent of** TWODIC's real-H² argument, and it is stronger: it does not need the
    restriction at 2.
* The C′-correction at 2 is right: central difference cocycle, then a global C′-class with the same restriction at 2.
  The image in `M₃` is unchanged. ✓

**Versus TWODIC §4.** TWODIC lifts a class from `Π/Γ₃`, using the full preimage of the w-axis T, whose kernel is all of
`L₃`. It needs E=512. LIFT lifts inside `J` from `M₃` and needs E=8192. Both are correct. LIFT's route loses 4 bits
because it pays `A₃+B₃` for the one-a weight-3 words before the central step, whereas TWODIC absorbs them into the central
kernel. "N≥13" is sufficient but not sharp. It is not an error.

### §5 and the screens
* The Faltings fixed-set obstruction is correct. Write `AU⁴+BV⁴=W⁴`: it is smooth diagonal of genus 3, with finitely many
  Σ-classes mod fourth powers. I also checked the Kummer fact at weight one ("its dyadic unit is not free"):
  `H¹(G_S,ℤ₂(1))` is determined by the sign and the S-valuations.
* F1 is correct: `(p/g)=−1` is impossible for square p. This holds for m=8 too, not only m=4 as stated.
* F2 is replayed. F3 and F4 are statements of non-claim.

## 2. Required fixes, by location
1. **§0 Review / priority and overlap (main fix).** LIFT does not cite `notes/z133/TWODIC.md`, which was committed two
   minutes earlier in the same wave. TWODIC §§1–4 contains the same seed shape (k↔m, h↔C, Q↔b), the same
   abelian-interpolation lemma and the same odd-weight j=3 lift with factor 16 and 120≡0 (8), through `Δ/Γ₅Δ`.
   * TWODIC §§6–9 additionally claims full nonabelian sections modulo `Γ_{m+1}Π` for **every** fixed m, with old bad
     support unbounded. That claim was not reviewed here.
   * LIFT should add a pointer and state its relation: §§3–4 overlap TWODIC §§2–4, and its odd-weight proof and `B_d`
     bound are alternative cleaner proofs.
   * Its §0 "at arbitrary fixed depth … after abelianizing" and §5 first bullet ("a cocycle of `M_d` need not solve the
     further nonabelian equations") must be scoped as "this note's method only". TWODIC claims the nonabelian fixed-depth
     lift by another route.
2. **§0 Scope, local matching at ∞.** In §2 the class-two section is matched at 2 and ∞. In §4 the class-three section is
   matched at 2 only, and the `C′` correction may change the `H¹(ℝ,ℤ₂(3))=ℤ/2` component. §4 says so, but §0 ("exact
   dyadic specialization … through geometric class three") should add "real local conjugacy only through class two;
   signs unchanged".
3. **§0 Scope, "weak".** State explicitly that the stronger local cusp/tangential Kummer tests at odd primes (TWODIC §5)
   are **not** met or addressed here.
4. **§1, the dyadic bound `|v₂(z_i−z_j)|≤ceil(log₂(4p⁸))`.** Give its source (presumably the GLN dyadic clause). The seed
   satisfies it with max |v₂| = 2 or 3. Drop the unexplained `g>p+m` or say why it is needed.
5. **§4.** Add one sentence saying that N≥13 is not sharp: lifting from `F/Γ₃` with full kernel `Γ₃/Γ₄∩J`, as in TWODIC,
   gives N=9.
6. **Minor.**
   * The anchor `POWER_LADDER_ES.md#L69` should be L68.
   * Make the sign convention for the added `S−w` class explicit (choose ±ξ).
   * Screen F1 also holds for m=8.
   * "(written additively under multiplication)" is garbled.

## 3. Coverage and what was NOT checked
* **Checked:**
  * §§1–4 line by line, by hand;
  * §5's Faltings and Kummer statements;
  * the screens;
  * a numeric replay of seed (2) at six parameter sets, including 8/131 and 8/241 and E=8192;
  * the LTE/`h_j` constants and the `M₃`/`C′` ranks, by a Lie dimension count.
* **Not checked:**
  * the GLN `Challenge.lean` line pointers (no local copy at the pin);
  * TWODIC §§5–9, the every-m nonabelian theorem;
  * the standard étale-homotopy and comparison facts of §2 (accepted as standard, same as TWODIC §3);
  * the point-push Kummer bookkeeping beyond the abelianized conjugator picture;
  * the §5 third-bullet compactness Assessment (unlabeled, plausible);
  * no Lean.
* **Triage recommendation:** METHOD-CX. The note shows that bounded-depth Galois-section tests (class ≤4 outer, or an
  abelianized moving ideal at any depth) with weak integral and dyadic tests are passed at every prime p, including the
  genuine failures 8/131 and 8/241. Such tests therefore cannot force ES. This should be merged with TWODIC into one
  FRONTIER §6 line. Record it on the WAVES line only; no STATUS change.
