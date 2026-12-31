# Hostile cross-lab review of z136 UNBIND (Opus, of Astra work)

Target: `notes/z136/UNBIND.md` at `4d71b5b98` (diff `fe0055107..4d71b5b98`: the lane adds only this note; no scripts or data).
Reviewer: Claude Opus (side agent z136-runbind). Scope as requested: form and substance, with §§0–4 (the Burgess
six-cycle and circle method) checked line by line, §5 checked against the cited proofs, and §6 replayed.

**Verdict: ACCEPT-WITH-FIXES (minor).** Triage **BARRIER-SCOPED** agreed. STATUS delta **none** agreed. I found no
error in a main deduction. Nothing here is a claimed proof or disproof of ES, and the note itself says so.

## 1. What was checked and how

### §1: definitions, identity (1) and the consequences of the Theorem (hand-checked)
* The payment denominators sum to `4/p` on Y (`1/(pN)+R/N=4N/(pN)`). ✓
* (1): `1−j²=4UV/(U+V)²`, so `(p+1/R)²/(1−j²)=16N²d²/(4UV)=4Ed²`, and `D>p²j²/(1−j²)≥p²j²`. Also `D≡3 mod 4`. ✓
* The reverse split of a doubled word into `r²/M` with `B(r)B(M)|Z`: an odd `|k|≤2z` forces `|h|≤z−1`. ✓
* The minimizer has `j<√(2H)/p≤√2/K²`, and payments need `D>p²/K²`, a ratio `>K²/2`. ✓
* Overlapping-pair remark: `log(output)=½(log arm₁ ± log arm₂)` and `j=tanh(|log w|/2)`. ✓ The remark even holds
  at `1/K` instead of `1/(2K)`, because payments need strict `j>1/K`. Cosmetic only.
* Non-vacuity family, `p≡−1 (11)`, `V=(p+1)/11`, `R=V+1`: I checked `N=V(p+11)/4`, `R≡3 (4)` and `V≡2 (4)`. Then
  `B(r)B(s)B(M)=(V/2)·2·(N/V)=N`, with `r²≡s²≡−M` and `r≡−s` (both reduce to `V≡−1`, `4N≡1 (mod R)`). ✓
  This was also replayed at `p=241`.

### §2: the launch at one prescribed prime (hand-checked line by line, then replayed)
* `p≡1 (8)` and `D≡11 (16)` give `E≡3 (4)`. Then `ED≡1 (4)`, so y is even and x odd. ✓
* Split `(x±1)/2=Cu²,Fv²`. C=1 contradicts minimality.
* The case D|C. I recomputed `(e/f)=(−1/f)` (from `D≡−p² mod f`) and `(f/e)=(−1/e)`, so the product is `(−1/E)=−1`.
  This contradicts reciprocity because one of e,f is `1 mod 4`. It also covers e=1 or f=1 (`C=D` or `C=ED`). ✓
* The case `C=e, F=Df`: `−D≡p²` mod e, so f is a square at e and e is a square at f. The cut condition leaves `C=E`. ✓
* Mod 4 gives u even and v odd. `4Ea²≡1 (D)` with `4E≡p²` gives `pa≡±1`. a is odd, since otherwise `D≡7 (8)`.
  `(a/D)=1` follows from `(−D/ℓ)=(ℓ/D)`. Then `(pa/D)=−1` forces `pa≡−1`, so `D|4Ea+p`. ✓
* `R≡3 (4)`. The identity `4Ev²=DR²−2pR−1` and `EUV=N²` I re-expanded by hand. ✓ `0<v<R`. ✓ `(U,V)=1`. ✓
* **Small-label deletion.** `N=Eac` gives `Ec(4a−pc)=pa²+1`. With `k=4a−pc>0` I get `16(pa²+1)≡p³c²+16 (mod k)`. ✓
  `R≥Ec²≍P²c²` gives `c≪P^{3/2}`. `τ(p³c²+16)=P^{o(1)}` gives `P^{3/2+o(1)}` deleted E per p, against a supply of
  `≫P²/(K⁴L²)`. ✓ At the same D, `Ed²=(p²+D)/4` is prime, so d=1. ✓
* The fields are distinct because `D↦D(p²+D)/4` is injective on squarefree values. ✓
* **Replay** (`chk.py`, ≈5 s, <2 GB vm). For all three F4 triples `(409,331)`, `(2521,1867)`, `(3361,331)` I checked:
  * D and E are prime, `D≡11 (16)` and `(D/p)=−1`;
  * the fundamental unit was found by continued fractions (785, 17713 and 16265 steps);
  * `gcd` identifies `C=E, F=D` exactly, with u even and v odd;
  * `R=(4Ea+p)/D` is integral and `≡3 (4)`, with `EUV=N²`, `(U,V)=1` and d=1;
  * (1) returns D;
  * the deletion identity `Eck=pa²+1, k|p³c²+16` holds;
  * `R>p⁵` at all three (`log₂R` = 733, 15096, 13891).

### §3: the Burgess six-cycle bound (2) (hand-checked)
* `‖T‖⁶≤tr((T*T)³)`. The closed paths are exactly `p₁²+p₂²+p₃²=q₁²+q₂²+q₃²`, with `O(P^{4+o(1)})` ordered tuples
  (fix four primes, then a two-square divisor bound). ✓
* Repetitions: an opposite pair leaves a 2+2 equation with `P^{2+o(1)}` solutions, times P, which is `P^{3+o(1)}`.
  A same-side repeat: fix two on that side and one opposite, again `P^{3+o(1)}`. Their trivial contribution
  `P^{5+o(1)}` is below the main bound. ✓
* Six distinct odd primes: the symbols are all evaluated at the lower points, so CRT gives `χ_m(n+t)`. This is a
  primitive real character to the squarefree (hence cube-free) modulus `m≍P⁶`. ✓
* Burgess at r=4 gives `(8P²)^{3/4}m^{5/64+ε}=P^{3/2+15/32+6ε}=P^{2−1/32+6ε}`. This is nontrivial, since
  `P²>m^{1/4}=P^{3/2}`. Then `P^{6−1/32}`, and the sixth root is `P^{1−1/192}`. ✓
* **The hypothesis is valid but should be cited precisely** (Fix 1). Burgess with r≥4 holds for **cube-free** moduli,
  but for general moduli only for r≤3 (Burgess 1963 II; Iwaniec–Kowalski Thm 12.6). Here m is squarefree because the
  primes are distinct, so it is fine.
* (3): `⟨g,Tf⟩=Σ_p c_p Cχ(p)` with `‖f‖₂≪PL^{1/2}` and `‖g‖₂≪(HL)^{1/2}`. The inequality
  `P^{2−1/192+o(1)}√H≤PH·P^{−.004}` needs `H≥P^{1.9976}`. That holds for `H=P²/L^{4b}` and for `H=P^{2−10⁻⁴}`. ✓
  The supports also fit: `D+p²≤8P²` and `E≤2P²`. ✓

### §4: the circle method (hand-checked; the main term was also checked numerically)
* Minor arcs. Dirichlet with `⌈H/Q⌉` gives `q>Q` on the complement, and `|α−a/q|≤1/q²` with `q≤H/Q`. Vaughan's bound
  then gives `sup|G|≪HQ^{−1/2}L⁴` for both initial sums. ✓
* `‖W‖₄⁴≤Σr₂(n)²≪P²L³`. Hölder (4,2,4) with `‖G1_m‖₄⁴≤sup²·‖G‖₂²` gives
  `P^{3/2}H^{3/4}Q^{−1/4}=PH(K⁴/Q)^{1/4}`. ✓ The power version gives `(10⁻⁴−.01)/4<−.002`. ✓
  Choosing the phases makes this an absolute (Markov-ready) bound. ✓
* Major arcs. They are disjoint because `Q³≪H` (holds; worth stating, Fix 5).
  * The F multiplier is `μ(q₀)/(2φ(q₀))` for `q=q₀,2q₀,4q₀`. The 4q₀ term is killed by `μ(q)` in G, as is every
    non-squarefree q. ✓
  * The Ramanujan sum `c_q(p²)=μ(q)` holds since `p>Q`. ✓
  * Total `μ(q₀)/(2φ(q₀)²)` per denominator. The sum is `∏_{l odd}(1−1/(l−1)²)`, the twin-prime constant 0.6602. ✓
  * The tail is O(H/Q): the β-integral is independent of a, so the exact coefficient sum applies. ✓
  * The full-line integral is H/4 (line measure, `t=(p²+s)/4`). ✓
* Substitution errors. Under SW, q and `1+|β|P²≤1+QK⁴` are log powers. Under GRH I get
  `QPL²(1+QK⁴)=P^{1.0201+o(1)}`, and `×P²L·Q³/H=P^{1.053}=o(H)`. ✓
* **Numerical check of the main term** (`circ.py`, <1 s). For eight primes `p≈2000–2150`, `p≡1 (8)`, `H∈{10⁵,10⁶}`:
  * `C(p)/(cH/4)` lies in 0.86–1.02 (0.97–1.01 at `H=10⁶`);
  * the minus-sign share lies in 0.43–0.59 (≈½).

  This is consistent with (3)–(4). My own independent heuristic (counting E in the class, the 2-adic weight 2·2 and
  the local factor `(l−2)l/(l−1)²`) also gives cH/4.
* The removal of `p|D` and of prime powers, the weight `≤L²` and `p≡1 (8)⇒D≡11 (16)` are all ✓.
* In the log case J is chosen after A,b and B after J,b, so the uniformities are in the right order. The
  Siegel–Walfisz ineffectivity is disclosed ("no effective onset"). ✓

### §5: no balanced payment or arm (hand-checked, using the cited proofs)
* X/S payments using p: the p-term is `≥p` and the other `≤(p+R)/4<p/2`, so `j≥1/3`. On S without p, `U+V<R`. ✓
* X without p: count `PL²/K`. ✓
* Y payments: `R|GΔ²+1` (from `V≡−U`, `Δ≡−2U`, `4GUV≡1`). ✓ `GdΔ≪P/K`. ✓
  * The divisor-mean argument holds: there are at most 3 prime factors above W, then ≤7 greedy groups, and the classes
    `≤2·2^{ω(m)}`. ✓
* Small labels: the five-letter grouping with exponents in [−2,2] exists prime by prime. With `4N=p+R` on X,
  `v≡w≡−1` and `v≠1`. The total |degree| is at most 10 on either side, so `K^{1/20}` is conservative. Then the count is
  `O(1+W/K)`, times volume `PT`, times `T` choices of R. ✓
* Large labels. I re-derived the zero families from the stated vanishing parameters.
  * **X** (`M=pe/f`): `r≡−s` gives `R|1+2bev=V+1`, which agrees with ALLOY §4 bullet 2.
  * The arms are `4A₀/(pV²)` and `4A₀/p<2/V`. `V=2⇒R=3⇒p≡5 (8)`. ✓
  * **X** (`r=pa/b`): the arms are `≥16A₀` and `4A₀`. Here ALLOY has `R|p+2bev`. This is consistent, and V≥4 is not
    needed in this case. ✓
  * **Y**: `N=A₀V` and the arms `V²/(4A₀)` and `1/(4A₀)` match the OFFSET §2 a,e-zero. `p=j₀k₀R−j₀−k₀`. ✓
    The count `PL²/T` holds, using `P≫j₀RT` for the rounding term. ✓
  * Equal roots and `rs=M` reduce to payments. ✓
* OFFSET's count is restricted to `R≤p²+1` (OFFSET §2). That covers every disjoint Y pair, since its output pays, so
  summing the dyads `T≤Q≪P²` is legitimate. ✓

### §6: replay
* The note's script ran unmodified in about 1 s and printed `(48,471),(37,336),(23,43)`, as claimed. All its asserts
  pass: p, 43 and E are prime; 43 is the first `≡3 (4)` non-residue; 84 convergents with no norm +1 and `x>p⁹`;
  `j>1/160` on every doubled word of every enumerated paid row.
* I hand-checked the logic:
  * the sign law `(l/R)=(l/p)` for `l|N` gives `(UV/p)=−1`, hence `p∤d`, `D≡3 (4)` and `(D/p)=−1`;
  * `z=(DR−p)/(2E)` with `Ez²−Dv²=1` (I re-expanded this), and `|z|≲86R/p²`;
  * every Pell solution is a convergent (Legendre);
  * a Y payment maps into the second X test at a=U, by `k=(4GU²+1)/R` and `kV=pU+t` (re-derived), with the stated
    loop ranges.
* An independent brute force of the sign law: all 1108 Y doubled words at `p∈{17,41,73,89,97}`, `R<3000` have
  `D≡3 (4)`, `(D/p)=−1` and `D>p²j²`. ✓

## 2. Required fixes (all minor; none changes a conclusion)
1. **§3, Burgess hypothesis.** State that r=4 needs a cube-free modulus (Burgess II / IK Thm 12.6; general moduli
   only r≤3). Add that m is squarefree and the character primitive *because* the six primes are distinct. Currently
   it reads "Burgess with parameter 4", with "cube-free" only in §0.
2. **Theorem part 1 / §2, the deletion.** Say explicitly that "this supply" means the E surviving the deletion of
   `O(P^{3/2+o(1)})` values per p. As written, "for each E in this supply every launch… has R>p⁵" reads as if it held
   for all E from §4.
3. **§5, large labels, the dependency.** "Use the **proofs**, not just the statements" of ALLOY §4 / OFFSET §§2–4
   needs one explicit lemma with exact pointers. It should say that those counts are **tuple-wise**: every
   distinct-root tuple whose selected elimination entry is nonzero is counted, whether or not its row also carries an
   escape.
   * This matters because OFFSET §2 phrases its exception row-wise ("Since the escape depends only on N and R, this
     also covers the other vanishing entries"), and its §0 count is "outside this escape".
   * Having read the elimination tables, I believe the tuple-wise reading is correct: every vanishing entry *is* a
     tuple in the zero family, and the J=0 case in OFFSET §4 reduces to it. But I did not re-audit every branch of
     OFFSET §§3–4 (the corner, the t,j,k parametrization) for hidden use of escape-freeness of the row.
4. **§0 Label wording.** "(Lean checks reported, unrefereed; LIT_SCOUT §2)" is attached to Dirichlet GRH and is
   unclear: say what Lean checked and which statement LIT_SCOUT §2 supplies (presumably the GRH PNT in progressions
   with error `√x log²(mx)`). Also add the review pointer to `Review:`.
5. **§4, small clarity items.**
   * State the disjointness `2Q/H<Q^{−2}` of the major arcs.
   * State that Vaughan's bound is applied to both endpoints with the same approximant.
   * In the log case, write the order of choices (J after A,b; then B) once.
6. Optional. In the §1 closing paragraph `1/(2K)` can be `1/K`. The §6 "Remaining gap" could also mention that the
   power-saving exceptional set might be reachable unconditionally (Montgomery–Vaughan-type zero-density arguments).
   I did not check whether the thin target set `{p²}` permits this.

## 3. Debate and challenges (none is a flaw)
* **What the barrier is worth.** It shows that the *bottom* of the Y cone (global D-minima, `D≤2H`) and every payment
  or disjoint-pair arm are separated by `j`-ratio `≫K`. The scope line correctly says this refutes descent in D
  only, not in R, overspend or other heights. A method that aims at D near `p²/K²` rather than at the minimum is not
  addressed, and the note does not claim it is. BARRIER-SCOPED is right; it does not rise to BARRIER-BROAD.
* **Strength versus trivial expectation.** `j>1/K` for payments is weak (payments are typically very unbalanced). The
  content of the theorem is that it holds **uniformly over all R, faces and pairs at almost all p**, with power
  versions under GRH. The novel pieces are:
  * the §2 Pell construction, which is clean and pointwise; the forced sign uses `(p/D)=−1`, `D≡3 (8)` and the cut
    condition;
  * the six-cycle Burgess bound, which is a standard style of argument but correctly executed. No priority is
    claimed, and none should be.
* **Falsifiers.** F1 (an odd square input) passes: Jacobi `(l/s²)=1` makes `(UV/R)=+1`, which is impossible, so no Y
  doubled word exists at all. The F4 examples replay. The 8-controls of F2 and the F3 composite transfer were not
  replayed.
* **Effective content.** There is none: the exceptional sets are ineffective in the log case (Siegel–Walfisz), and
  with an astronomically small η under GRH (`T^{−.0002}` with `T=K^{1/100}`). The note says "no effective onset",
  which is correct.

## 4. Coverage pin
* **Checked by hand:** §1 definitions and consequences; §2 in full; §3 in full; §4 in full (constants, uniformities,
  regimes); §5 payments, small labels and the zero-family arms and counts; §6 logic.
* **Replayed:**
  * the §6 script (unmodified);
  * the §2 construction at the three F4 triples, including the deletion identity;
  * the §1 family at p=241;
  * the sign law by brute force;
  * the §4 main term and the ½ minus share, numerically at small P.

  Scripts were run from a mktemp scratch directory and not committed. Each was `ulimit -v 2000000` with
  `timeout 45` and took ≤5 s.
* **Not checked:**
  * PORCH §4 was only read: its statement fits the use at `R>p⁵`, but I did not re-verify its proof;
  * the full proofs of ALLOY §4 and OFFSET §§2–4, beyond the elimination tables and zero families (see Fix 3);
  * the ALLOY §2 completeness of the paid-row types used by the §6 enumeration;
  * the F2/F3 screens;
  * priority and literature;
  * the CONE §1 identification of D, beyond identity (1).
