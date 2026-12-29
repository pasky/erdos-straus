# Hostile cross-lab review C: z129 BRIDGE §§4–5 (`notes/z129/BRIDGE.md` at `f14f0984b`)

Reviewer: Claude Opus (side agent z129-rbridgec). Author lane: Astra. Brief: supplementary rigor for §§4–5 — exact
cost in conditional intensity, pruning scope, §5 progressions. Earlier reviews A (`284771b08`) and B (`f37c704fd`)
covered §§1–3 at `d4b891c39`; I re-checked §§1–3 only where §§4–5 use them.

Context read: `git show f14f0984b:notes/z129/BRIDGE.md`. The diff `d4b891c39..f14f0984b` touches only that note:
+41/−2 lines, i.e. the second §0 Result, the Label edit, §4 and §5. There are **no scripts or data**. I also read
RELAY at `397dfcfb6` (all of §§1–7) and the later RELAY diff `397dfcfb6..30d58b9d2`. That diff is wording, the
`B→K₀` and `J→J_mom` renamings, a restated §5 index list and the compactness correction. It changes none of the
machinery that BRIDGE §4 uses. I skimmed the verdicts of RELAY reviews I/J (`8a8bf8368`, `e19a0ac39`) on §§4–7 at
`397dfcfb6`. Both were ACCEPT-WITH-FIXES and found no mathematical error.

**Verdict: ACCEPT-WITH-FIXES.** I found **no mathematical error** in §4 or §5.
* §4's intensity accounting checks out: the pruned mean loses at most `U^{O(1)}Z^{ε−c₃/2}`. That is negligible against
  RELAY's lower mean `≫U^{(3−α)/4}(log U)^{−O(1)}`, uniformly in the small digits.
* The k-dependent leftovers are `H^{1−c₂}` inputs, far below RELAY's allowance E.
* §5's progression count and resonance reduction are correct.

The fixes are scope, label and wording: an under-specified second §0 Result, a Scope line not updated for §§4–5, one
misleading phrase about the lower intensity, terminology, and notation clashes. **Triage BARRIER-SCOPED agreed; STATUS
delta none agreed.** There is no CLAIMED proof, and nothing here bears on ES at any specific p.

## 1. What I checked, line by line

### §4 opening: why pruning is needed
* RELAY's allowance is `E=H exp(−U^{(3−α)/4−η})`, with `Z=exp(U^β)` and `β=(1+α)/4`. Then `E ≪ H Z^{−C}` for every C
  iff `(3−α)/4−η>(1+α)/4`, i.e. `η<(1−α)/2`. This needs α<1, which is the same condition as β<1/2. ✓
* For α≥1 (and η>0) the §§1–3 bound `H Z^{−c}` is already `o(E)`, so §4 is only needed for α<1. This matches §0's
  "Even when α<1". The note never states the η condition explicitly (F4).

### §4 proof, part 1: the k-dependent selections
* **Hypersurface.** Take an irreducible factor F that depends on k. Write `F=Σ c_i(G,d,j,Y)k^i`. The `c_i` have gcd 1
  in `ℚ(G,d,j)[Y]`: a common factor of positive Y-degree would split F, since F has positive k-degree. So
  `Σu_i c_i=R(G,d,j)≢0`, and off `R=0` no k-constant root exists. ✓
* **The specialized factorization.** A k-constant root of the specialized product is, by pigeonhole over infinitely
  many k, an identical root of one global factor. So off the hypersurfaces, k-constant roots come only from k-free
  factors. ✓
* **Line test.** For fixed `(G,d,j)` in the tables, k runs over an interval of length `≍H/m=H^{1−o(1)}`, since
  `m≤Z^{2.003}`. §2 leaves `O(N^{1−c₁})` exceptional k. The sum over `Z^{O(1)}=H^{o(1)}` index triples, `D³` factor
  selections and a `Z^ε` menu gives `H^{1−c₁+o(1)}=O(H^{1−c₂})`. ✓
* **Comparison with E.** `H^{1−c₂}=o(E)`, because `(3−α)/4−η<1`. ✓
* **Completeness of the pruning.** Take a non-deleted index and a donor that was not set aside. Any success must then
  be k-constant, hence come from k-free factors, hence its index was deleted. So no non-old success survives. ✓
* The proof deletes *more* than the theorem says, namely whole hypersurfaces even where no success occurs. Supply for a
  smaller table implies supply for the stated one (F5c).
* **The deletions are fixed in advance.** They depend only on `(p, menu)` and on `(G,d,j)`, and are request-independent.
  This is what RELAY §3 needs: the index set is fixed before the interval experiment, Bernoulli independence and
  disjointness at r are inherited by subsets, the periods are unchanged, and the transfer error is still
  `Z^{O(J_mom)}/H`. ✓

### §4 proof, part 2: the structure of the deletions
1. **Hypersurfaces `P(G,d,j)≢0`.** Pick a nonzero j-coefficient `c(G,d)`.
   * If `c(G,d)=0`: for fixed d, either `c(·,d)≡0`, which happens for ≤D values of d, or there are ≤D roots in G. So
     `Σ_{c=0}1/(Gd)≪L·D·Z^{−.009}`.
   * Otherwise there are ≤D roots in j. Relative to a progression of step `s≤Z^{.003}` on a dyad `[J,2J)` this is
     `≤Ds/J≤Z^{−.9+.003}`.

   Both are of deletion type 1 or 2. ✓
2. **j-dependent k-free selections.** I used §2 on `j=j₀+st`.
   * The line length is `J/s≥Z^{.95−.003−o(1)}`. Indeed `4Gd≤4A D₀ Z^{.04}=Z^{.04+o(1)}`, so `j≥Z/(4Gd)≥Z^{.95}`; the
     note's `Z^{.9}` is safe. ✓
   * Off a `(G,d)`-hypersurface, which is type 1, the j-constant roots come from j-free factors. Such successes depend
     only on `(G,d)`, and §2 along G (dyads `≥Z^{.009}`) and then along d puts them in a type-1 set of relative size
     `≪Z^{−.009c₁}`.
   * The type-2 set is one fixed set of j for each `(G,d)`, small in **every** progression, because §2 is applied
     separately on each progression line. ✓
3. **Constants.** The worst branch is the rational one: `c₁=σδ/2<β/(8D)`. That gives
   `c₃≈.009·c₁≈10⁻³β/D`. This is positive, as claimed. It is tiny, and so is the admissible ε<c₃/2 (§3 below).

### §4 proof, part 3: the cost in conditional intensity (the core of the brief)
* **Per index.** At fixed `(G,d,s)` the j's in a full dyad form one progression mod s (s is prime to 4Gd by RELAY's
  coprimalities: s is prime to 6P, to a and to g, and A, D₀ are supported on P). Each such j carries weight
  `1/r=s/(4Gdj−1)≍s/(GdJ)`. So a full dyad costs `O(1/(Gd))` without primality, and type 2 costs `O(Z^{−c₃}/(Gd))`. ✓
* **Cost of dropping primality.** It costs a factor ≍L (the number of j-dyads in `(sZ,sZ²]/(4Gd)`). BT would give
  `log L`. L is a power of U, so this is absorbed. ✓
* **The V-moment.** `V(G,d)=#{s₀≤Z^{.002}: s₀|q+4Gd², (s₀,2d)=1}`.
  * For fixed d, two such `s₀,s₀′` put G in ≤1 class modulo `l=lcm≤Z^{.004}`.
  * The harmonic sum over `G∈[Z^{.009},Z³]` in that class is `≤1/G_min+3L/l≪U/l`, since `l<G_min`.
  * There are at most `τ(l)²` pairs per l, so `Σ_l τ(l)²/l≪L⁴`. With `Σ_d 1/d≪L` this gives
    `Σ V²/(Gd)≪U^{O(1)}`, uniformly in the digits of q.
  * Toy replay: 2,000 random `(q,d,s₀,s₀′)`, zero instances of more than one G-class. ✓
* **Deletion 1.** By Cauchy:
  `L·Σ_{E₁}V/(Gd) ≤ L(Σ_{E₁}1/(Gd))^{1/2}(ΣV²/(Gd))^{1/2} ≪ U^{O(1)}(L²Z^{−c₃})^{1/2}`. ✓
  * **Sublattice check.** RELAY's `(G,d)=(Ag,D₀a)` lie on a sublattice where `E₁` might be relatively dense. But the
    note sums `1/(Gd)` over **all** integers in `E₁`, a superset, so the bound is valid. ✓
* **Deletion 2.** `Z^{−c₃}·L·ΣV/(Gd)`, with `ΣV/(Gd)≪U^{O(1)}` by Cauchy against `Σ1/(Gd)≪L²`. ✓
* **Multiplicities.**
  * The factors n (`s=ns₀`) and w-tuples number `U^{O(1)}`.
  * At fixed `(G,d,s,r)` at most one w and one alternative of the K-list occur (RELAY §6 disjointness). So K does not
    multiply the deleted mass beyond `U^{O(1)}`.
  * The step is `s≤n·Z^{.002}≤Z^{.003}`. ✓
* **Comparison with RELAY's lower mean.**
  * RELAY (4)/(12) give `b≫L³/(ADBJT²/K)(log L)^{−K₀}≥U^{3β−α}(log L)^{−K₀}=U^{(3−α)/4}(log U)^{−O(1)}`, which grows.
  * The deletion is `U^{O(1)}Z^{ε−c₃/2}`, so `b′≥b/2` and `Λ′≤Λ_max`, uniformly in the digits.
  * RELAY §3's condition `J_mom Λ_max/b′²+J_mom²/b′²=o(1)` therefore holds with `b′`.
  * The note calls b RELAY's "worst inverse-logarithmic lower intensity". That is misleading: b is a positive **power**
    of U with inverse-log losses (F6).
* **Centering.** The centering uses the actual pruned mean `Λ′`, a deterministic function of the small digits. ✓
* **§§4–5 and §7 of RELAY.**
  * In RELAY §5, `d=a` and `G` is squarefree; in RELAY §4, `n=1`. The same V-moment applies.
  * §7 inherits §6 at α′. Its Z′ satisfies `Z′≥Z`, so the bounds are only easier. ✓

### §4 statement and its scope
* **Family consequence.** "Any family … of size larger in order than the exception allowance … still has untransferable
  answers at almost every one of its primes" is correct if `|F|/E′→∞`, where `E′=E+O(H^{1−c₂})`.
  * It holds for **any** family, even one chosen after seeing the exceptional set: `|F∩E′|≤E′=o(|F|)`.
  * So "fixed for this experiment" is unnecessary, while "larger in order" is ambiguous (F5a).
* **Size conditions.** "Under §1's size conditions" silently restricts the RELAY interval to `[1,H^B]` and the target to
  `p≤H^B`. RELAY itself allows any interval. This must be visible in the theorem and in §0 (F5b).
* **What the theorem says.** It is an existence statement: some supplied answer is untransferable. It does not say
  that the actual table answers at a donor are all untransferable. The note's wording is accurate here.

### §5: progressions modulo `M≤Z^C`
* **Count of k per index.** For a residue a mod M, `mk≡a+4Gd² (M)` is solvable iff `gcd(m,M)|a+4Gd²`. Then k lies in
  one class mod `M/gcd`. The count is `H·gcd/(Mm)+O(1)`, and `Mm=H^{o(1)}` makes the `O(1)` negligible.
  * Toy replay: 400 random index/modulus/residue cases, with M ranging over random moduli, multiples of r, multiples of
    s and multiples of 4Gd. The maximum `|count−prediction|` was `0.94`, i.e. within the `O(1)` term. ✓
* **The gcd bound.** If `r∤M`, then `gcd(m,M)=gcd(s,M)≤s`. This **uses that r is prime** in the actual tables, unlike
  §1, which drops primality (F11). Asserted in the toy run. ✓
* **The divisor majorant.** `gcd≤Σ_{b|gcd,b≤Z^{.003}}b` holds.
  * For `(b,4Gd)=1` the j's with `b|4Gdj−1` form one class mod b; otherwise there are none.
  * So the count is `O(J/b)` (`J≥Z^{.9}>b`), b cancels, and type 2 gives `Z^{−c₃}` relative.
  * Type 1 costs `Hτ(M)L/(MGd)` per `(G,d)`, against `Σ_{E₁}1/(Gd)≪L²Z^{−c₃}`.
  * `τ(M)=exp(O(CL/log L))=Z^{o(1)}`. The total is `(H/M)Z^{−c₃+o(1)}`, so `c₄` can be taken independent of C. ✓
* **k-dependent leftovers.** `O(H^{1−c₂})=o((H/M)Z^{−c₄})`, since `M≤Z^C=H^{o(1)}`. ✓
* **Resonance (r|M).**
  * At most C primes `r>Z` divide M.
  * The class of q mod r fixes `4Gd²` (`<Z^{.06}<r`).
  * Within one normalization `(A,D₀)`, `g` is the **squarefree part** of `4Gd²/(4AD₀²)=ga²` (odd-exponent primes),
    not its radical (F8). Then a, then s (`s<4Gd`, `sr≡−1 mod 4Gd`), then j are determined.
  * Different normalizations can give different `(G,d)`: e.g. `Gd²=24` arises from `(6,2)` and `(24,1)`. The note
    correctly lists the candidates per normalization.
  * Toy replay: 7,679 RELAY-shaped indices over four normalizations with `Z=400`. Each `(r,A,D₀,q mod r)` bucket
    holds exactly one `(G,d,j)`, and explicit reconstruction (squarefree part, s, j) failed 0 times. ✓
* **Necessity of the resonance list: confirmed.** Take an index `(G₀,d₀,j₀)`, `M=m₀=s₀r₀≤Z^{2.003}`, and the class
  `q≡−4G₀d₀² (m₀)`. Then k is integral for every q in the class, and the RELAY small test `s₀|q+4G₀d₀²` is automatic.
  * Review B's non-old reading `Y−a+(G−G₀)²+(d−d₀)²+(j−j₀)², Y−b, Y−c` (with `(a,b,c)` a solution at p) then succeeds
    at **every** q of the class.
  * Its outputs are exactly the k-constant roots at the resonance specialization, i.e. the note's candidates.
  * So the exclusion is necessary and the candidate list is the right one. The note asserts this in its last sentence
    without exhibiting an instance (F10).
* **The integer caveat is needed and correct.** For `M` up to `exp(CU^β)`, prime equidistribution in a single class is
  beyond Siegel–Walfisz/BV, because of possible exceptional moduli. RELAY supply on that class is also not given by an
  absolute E unless the class has `≫E·Z^{c}` primes. So §5 is genuinely an integer statement.

## 2. Challenges (none invalidates §§4–5)
1. **How strong §4 is.** §4 is the substantive addition. Since RELAY's E is stretched-exponentially smaller than any
   `HZ^{−C}` for α<1, §§1–3 alone left open a "rare favourable donor family" escape. §4 closes it **for the supply
   theorem used as a black box**: the guarantee can always be met by answers on which every menu reading returns only
   donor-independent (old) triples. It is still scoped to readings polynomial in `(G,d,j,k)`, as in reviews A and B.
   * It is not polynomial in RELAY's finer data `s,r,A,g,a,D₀` or ownership factors.
   * The inherited fix (review A F1) applies verbatim to §§4–5.
   * Non-algebraic donor arithmetic (gcds, reduction mod p, divisor choice) is untouched. This confirms BARRIER-SCOPED.
2. **The menu cap and vacuous readings.** Review A noted that a menu of about `Z³` vacuous readings covers every
   tuple. §4 explicitly needs a menu of `≤Z^ε` with `ε<c₃/2≈5·10⁻⁴β/D`, which is consistent. Scope still states the
   unrestricted "menu after seeing p" of §1 (F3).
3. **Effectivity and onset.** Asymptotic only. `Z^{c₃/2}` must beat `U^{O(1)}` with `c₃≈10⁻³β/D`. That needs `U^β`
   of order `10⁴D·log U` or more, i.e. astronomically large H, and RELAY is ineffective anyway (BV via
   Siegel–Walfisz). This is no defect, but the label should say "ineffective" for §4.
4. **Does §5 add anything beyond §§1–4?** Yes, a little: it is the natural guard against designing transfers on one
   donor progression, and the resonance phenomenon is real. It is fine as a remark-level barrier inside the same
   FRONTIER §6 line.

## 3. Required fixes, by location
* **F1 (§0, second Result).** Add the following:
  * p fixed and `p≤H^B`, with donor intervals inside `[1,H^B]`;
  * a menu of `≤Z^ε` readings with ε small in terms of `B,D,β`, and readings polynomial in `(G,d,j,k)`;
  * the exceptions are RELAY's count plus `O(H^{1−c₂})` inputs, depending on p and the menu.

  Replace "progression of cost `Z^{O(1)}`" by "residue class modulo `M≤Z^C`". Add "counted over integers, per
  reading".
* **F2 (§0 Label).** Split the label:
  * §§1–3 and §5: elementary, with §5 using only the RELAY table shape (r prime);
  * §4: PROVED rel. RELAY §§2–7 at `397dfcfb6`, i.e. rel. maximal-endpoint BV (ineffective), BT, Mertens and the
    divisor bound, with RELAY §§4–7 reviewed ACCEPT-WITH-FIXES (reviews I, J). Note that RELAY's later edits at
    `d6e13cdad`/`30d58b9d2` do not touch the machinery used here.
* **F3 (§0 Scope).** Update for §§4–5:
  * the menu cap `Z^ε` (as opposed to §1's per-reading multiplication);
  * §4 is an existence-of-untransferable-supply statement about the black-box supply theorem;
  * the integer, not prime, caveat of §5 and its resonance list.
* **F4 (§4, first paragraph).** State `η<(1−α)/2`. Note that for α≥1, §§1–3 already give `o(E)` directly.
* **F5 (§4 theorem).**
  * (a) Replace "of size larger in order" by `|F|/E→∞`, and drop "fixed for this experiment", or say that it is not
    needed.
  * (b) Make the size restriction (`p≤H^B`, interval ⊂ `[1,H^B]`) explicit.
  * (c) Say that the proof deletes a superset: whole hypersurfaces plus the success indices.
* **F6 (§4 proof, intensity paragraph).** Replace "RELAY's worst inverse-logarithmic lower intensity" by the explicit
  `b≫U^{(3−α)/4}(log U)^{−O(1)}`. State that `b/2≤Λ′≤Λ_max` uniformly in the digits, so RELAY §3 applies with `b/2`.
  Write out the Cauchy step, including that `E₁` is summed over all integers (a superset of the `(Ag,D₀a)` lattice).
* **F7 (§4 proof).** Say that dropping primality costs ≍L j-dyads, absorbed in `U^{O(1)}`. Say that K-list alternatives
  and w-tuples do not multiply the deleted mass, by RELAY §6 disjointness.
* **F8 (§5 Resonance).** "Squarefree kernel" → "squarefree part (primes to odd exponent)", matching RELAY's
  correction at `30d58b9d2`.
* **F9 (notation).** In §4, J denotes a j-dyad, which clashes with RELAY's ownership factor J and moment order `J_mom`.
  B denotes both the height exponent and the denominator `B(x)`, and clashes with RELAY's B. Rename, e.g. `J_dy` and
  `B_ht`.
* **F10 (§5, last sentence).** Exhibit the instance: `M=m₀` with review B's reading succeeds on the whole class. State
  precisely what "excluding the explicit candidates" means: q counted only if it has a non-old success that is not a
  candidate output at a resonance index. State that `c₄` is independent of C.
* **F11 (§5).** Flag that `gcd(m,M)≤s` for `r∤M` uses primality of r in the actual tables.
* **F12 (§0 Review).** Cite reviews A, B and this review C (§§4–5).

## 4. Coverage and what I did not check
* **Hand-checked:** all of §4, including the intensity accounting, the V-moment, Cauchy, the j lower bound, the step
  bound, both deletion types and the menu/union, and its interface with RELAY §§2–7 (the means (4)/(12), the §3 moment
  condition and transfer, disjointness, periods). Also all of §5, including the progression count, the gcd bound,
  divisor majorization, resonance reconstruction and the necessity example. In §§1–3 I re-derived only what §4 uses:
  the §2 e≥2 determinant exponent margin at e=2, the prime list, the resultant step and the rational-branch prime/divisor
  split, plus the §3 hypersurface argument.
* **Toy replays** (uv + sympy, `ulimit -v 2000000`, 90 s cap, scratch `/tmp/tmp.pddMuUxhhv`, one process):
  * resonance uniqueness and reconstruction on 7,679 indices;
  * 400 progression k-counts;
  * 2,000 lcm-class checks.

  All passed. These are sanity checks of finite arithmetic only, with no asymptotic content.
* **Not checked:**
  * RELAY's BV/BT error chain, the Bernstein/Markov moment and the interval transfer (taken from RELAY and its reviews);
  * the §2 rational branch estimate (2) beyond the exponent level (reviews A and B checked it);
  * the extension to readings that use `s,r,A,g`;
  * priority;
  * any numerical onset.

## 5. Triage
BARRIER-SCOPED (merge into the single BRIDGE line of FRONTIER §6: "bounded-degree algebraic readings of RELAY terminal
tables transfer only on `HZ^{−c}` donors, and pruning all non-old successes preserves RELAY supply off the same E;
progressions only via resonance candidates"). STATUS delta: none. No CLAIMED proof; no major flaw.
