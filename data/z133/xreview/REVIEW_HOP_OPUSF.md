# Hostile cross-lab review of z133 HOP §7 (Opus, reviewer F) — `notes/z133/HOP.md` at `05aa09888`

Reviewer: Claude Opus (side agent z133-rhopf). Author lab: GPT/Astra. Object: the diff `aa857fc3d..05aa09888`. It touches
only `notes/z133/HOP.md`: the new §7 (61 lines) and the §0 "Separate result (§7)" paragraph. There are no scripts or data
in the diff, and the note claims no computation for §7.

**Verdict: ACCEPT-WITH-FIXES.** I found no CLAIMED proof of ES and no major flaw. Every exponent, quantifier, gcd and
order-of-choice step in §7 checks out by hand. The fixes below are wording, scope and readability. None affects
correctness. Triage **NULL** is acceptable, and STATUS delta `none` is correct (§5).

## 1. Coverage

* **Checked line by line by hand:** all of §7.1 and §7.2, and the §0 §7 paragraph. That includes the interface identities,
  the gcd, the lock hypotheses (via CHARGE §3 (2) at `05aa09888`, re-read for this), the sizes in (18), the levels, the
  prime supply, the removal of non-unit pairs, (19), the Cauchy/Weil bound (20), Erdős–Turán, the arc, the count, the
  terminal CRT, the onset and the uses of ℓ.
* **Interfaces re-derived:** I re-derived §4's size claim for the CHARGE lock ("k≥p^.94, x/k≤p^.06, coefficient ≤p^.06,
  root ≤p^.08") from CHARGE (2): the left sides are `O(p^.28+p^.22)` and `O(p^.88+p^.60)`. I also re-derived §6's
  `ℓ≪L²` use.
* **Toy replays** (scratch in `mktemp -d`, uv + sympy/numpy, `ulimit -v 3e6`, each run under 60 s, not committed):
  1. *Chain arithmetic and true minima.* I took a hard prime `p=10¹⁸+2481` (≡361 mod 840). Levels: `m₀=37·2011`, then
     `m₁=13·1123`, with split primes ≡1 and 3 mod 4. The next pair was chosen to make `s` small (the §7.2 mechanism).
     Results: `y₀=3650·1232=4,496,800` and `y₁=939·278=261,042`. The following all hold: `m|4p+y²`, `K≡3 mod 4`,
     `0<K<p`, `x=FV`, `mV=p+Fy²` and `gcd(Fy,x)=F` exactly. I brute-forced both types over all `G|x`, `d|x/G` and
     `h<y`, with gcd exactness, using a square-residue table. Neither level has debt `<y`. So the exhibited debt is the
     true minimum at these two toy levels. CHARGE (2) itself fails at this toy scale, as expected. The minimum check is
     therefore independent evidence, not a test of the lock.
  2. *Weil input.* I took 300 random cases at primes `l∈{1009,…,20011}`, including frequency zero. The complete sums of
     `e((c/(ab+1)−c/(a′b+1)+hb)/l)`, with poles excluded, satisfy `max|S|/√l=2.49`. That is within the bound of 4 for
     two finite simple poles plus a linear twist.
  3. *Arc mechanism.* Setup: `m=101,003,939` (two split primes of sizes about `M^.25` and `M^.75`, `M=10⁸`), a fixed root
     r, and the §7.2 pair ranges at η=.995 (49,057 pairs). The values `4r(ab+1)⁻¹ mod m` fall in `[0,θm)` with fractions
     .1006/.00927/.00100 for θ=.1/.01/.001. The actual β-window `(M^.89,2M^.89]` gets 6,423 hits against 6,403 expected.
* **Not checked:**
  * §§1–6. The earlier reviews A and B were at `8b49e6278`, and §§4–6 postdate them; whether they were reviewed is not
    my scope. I used only the §4 and §6 interfaces above.
  * Proofs of the GRH prime-progression estimate, the least-nonresidue bound and the rational Weil bound. They are cited
    as standard; I checked only that their hypotheses are met.
  * Priority.
  * Asymptotic-range numerics. These are impossible, since the onset needs `log p ≳ 8·10⁶`.

## 2. Main deductions, line by line

**Interface.** G=1, `u=F y`, `m=4F−1`.
* Integrality: `4F≡1 (m)` gives `4F²y²≡Fy²` and `4(p+Fy²)≡4p+y²`. So `m | p+4u² ⇔ m | 4p+y² ⇔ y≡±√(−4p)`. This is exactly
  `y_i≡r_i`.
* `4x m = p(m+1)+4F²y²` gives `x=F V`, `mV=p+Fy²`.
* `gcd(Fy,FV)=F·(y,V)` and `(y,V)|p`, which is 1 since `y<p`. So the credit is F and the debt is y, exactly.
* `mK≡1 (4)` gives `K≡3 (4)`. `K≤(p+p^{.12})/M<p`. `(K,x)|(K,p)=1`.

**Lock.** CHARGE §3 with `t=m`, `g=1`, `U=Fy`, `R=U²`, `D=F`, `W=y>1`.
* The sizes are `x/K<(m+1)/4`, `R,W` tiny and `K∼p/m≥p^{.98}`.
* Both inequalities in (2) hold with huge margin: the larger left side is `≍M^{21.1}≤p^{.43}`.
* So y_i is the unrestricted minimum over both types, all G and all credits. ✓
* Caveat (Fix 1): CHARGE §3 says that every minimizer has credit `bD=bF` (`G=b²`). So "the new credit" is the
  **exhibited** minimizer's credit. Other minimizers, if any, have credit `bF`, which need not divide `y_i`.

**Sizes (18).**
* `ab∈(UV,4UV]=(M^η,4M^η]` ✓.
* `y_i=F s ≍ M^{1.885}` ✓.
* `F_{i+1}/y_i^{.525}≫M^{.995−.98963}=M^{.0054}`, and `.995/1.885=.52785` ✓.
* `y_{i+1}/y_i≤8M_i^{−1.885(1−η)}=8M_i^{−.009425}` ✓.
* `u≪M^{2.885}=p^{.0577}` at i=0 ✓.
* `R`: `.02η^R L≥10⁴ log L` gives `R∼log L/|log η|≈200 log L` ✓. Also `M_R<L^{10⁴/η}` ✓.
* Terminal: `D m_R≤4M_R^{1.8}<M_R^{1.885}` ✓.

**Separation of the primes** (cryptic in the note, but true). For large M:
* `a≤2M^{.24875}<M^{.25}<q₁`;
* `2U<q₁` (needed for pole distinctness);
* `M^{.116}<q₁` (frequencies are units);
* `2q₁<M^{.74625}<b≤2M^{.74625}<M^{.75}<q₂`.

So a and b are units mod m, and distinct from m's primes. Here `M^{.00125}≥L^{12.5}`.

**Supply.** The condition `(−p/·)=1` is a character mod 4p that is nontrivial at p. Twisting by the classes mod 4D keeps
it nonprincipal (`p∤4D`).
* GRH error: `√U L²` against a main term of about `U/(D log M)`. The ratio is `M^{.122}/L³→∞` ✓.
* For a≡1 (4), splitting is `(a/p)=1`. For b≡3 (4), it is `(b/p)=−1`.
* `ab≡4f₀−1 (4D)` gives `F≡f₀ (D)` ✓. `(4f₀−1,D)=1` is exactly what makes b's class a unit class ✓.

**Removal.** For each a and each `q|m`, at most `V/q+1` values of b satisfy `q|ab+1`. That gives
`O(U(V/M^{.25}+1))=o(N)` ✓.

**(20).**
* Cauchy–Schwarz with b outer (count ≤V), extended to all integers in (V,2V]. The zero convention makes the pair-dependent
  removal exactly "poles excluded" ✓.
* Diagonal: `≤(U+1)V`.
* Off-diagonal: the complete sum mod m factors by CRT, with unit local scalars and the twist split.
* At each `q|m`, the points `−1/a≠−1/a′` are simple poles with residues `c/a`, `−c/a′≢0`. So the function is not
  `g^q−g+const`, at every frequency including h=0 (a pole of `g^q−g` has order divisible by q). Weil gives at most
  `4√q`, so the complete sum mod m is at most `16√m`.
* Completion over an interval of length V<m costs `O(log m)` ✓.
* Relative bound: `|T|/N ≪ D²log²M(U^{−1/2}+M^{1/4}V^{−1/2}√log M)`. The exponents are `−.124375` and `−.123125` ✓.
  With `D²≤M^{.004}`, this is `≪M^{−.118}` ✓. The note's `(log M)³` is generous.
* The bound is uniform in the unit e and valid for arbitrary subsets of the a and b sets ✓.

**Erdős–Turán.**
* Each frequency `h≤M^{.116}` gives `e=4rhD⁻¹`, a unit, because `h<q₁`, `(D,m)=1` by size and `r` is a unit. The shift
  `s₀` is only a phase.
* Discrepancy: `≪M^{−.116}+M^{−.118}log M` ✓.
* The j-window `((M^β−s₀)/D,(2M^β−s₀)/D]⊂[0,m)`, since `s₀<D<M^β` and `2M^β/D<m`. Its normalized length is
  `≥M^{−.112}/4`, which beats the discrepancy by `M^{.003}` ✓.
* Count: `≫M^{.995−.112−.004−o(1)}≥M^{.87}` ✓. At most one j per pair. Labels are distinct by unique factorization ✓.

**Order of choices.** Forward: m₀ first. Then, at step i: fix `r_i`, then choose `(a,b)` and `s_i` jointly, which fixes
`y_i` and hence `K_i`. Then pass `m_{i+1}` on.
* K_i is fixed only after m_{i+1} is chosen. This is consistent with "Construct forward".
* Prescriptions on `s_i`, `F_{i+1}` and the terminal class are applied with uniform constants. The GRH and Weil
  constants are uniform in D, f₀, s₀ and r ✓.
* "ℓ in every debt and credit after the first": `D=ℓ≤M^{.002}` (since `M≥L^{10⁴}`), `f₀=0` (`4·0−1=−1` is a unit), and
  `ℓ|y_R` by the terminal class ✓.

**Levels.** `K_i∼p/m_i`, and `m_i/m_{i+1}≥M_i^{.005}/4`. So the levels are distinct and strictly increasing ✓.

**Onset.** Vacuous unless `p^{.02}≥L^{10⁴}`, i.e. `log p≳8·10⁶`. Every "for large M" step then has polylogarithmic or
power margin. The note claims no effective onset; it would help to state this magnitude (Fix 5).

## 3. Debate: what §7 does and does not buy

* **Baseline.** Plain CRT (fix m_{i+1} first, then `y≡r (m_i)`, `y≡0 (F_{i+1})`) already gives `F|y` with
  `s≤m_i≈M`. That is a credit fraction of `η/(1+η)=.4987`. So the "half-height" line is passed by the inverse-arc device
  by only about `.03` in log height. Optimizing the split `U=M^θ` in (20) gives at most about `.532` with this Weil
  input. The improvement is genuine, but small and method-bound. The note should state the elementary baseline (Fix 4):
  "Why the inverse matters" gestures at it without the number.
* **Not a whole-debt chain.** The uncredited cofactor `s_i≈y_i^{.472}` is dropped, and the new debt is
  `y_{i+1}≈y_i^{.995}`, unrelated to `s_i`. So nothing here approaches the FRONTIER target "Sustain whole-debt decreases
  to payment", which requires full credit. The note says so explicitly ("not a chain of whole-debt decreases") ✓.
  The chain is about 200 log L strict decreases of unrestricted minima, pointwise at each large hard p, relative to GRH.
  That is far more steps than the fixed-length whole-debt chains, but with only partial credit. Compare CHARGE §5:
  credit there is `≤p^{o(1)}` against `p^{.025}` debts; here it is more than half the log height.
* **No half-height barrier is recorded.** No such barrier appears in STATUS or FRONTIER (I grepped). So §7 refutes and
  supersedes no master-file entry.

## 4. Falsifier screens for §7

The table in §0 was not updated for §7. I checked the screens anyway:
* F1: b≡3 (4) split for −p is impossible at an odd square ✓.
* F3: primality enters `(y,V)|p` and the lock ✓.
* F2 and F4: no prediction ✓.
* All sampling fixes p ✓.

## 5. Required fixes (all minor)

1. **§0 "Separate result (§7)", and §7.1, sentence "Each new credit itself divides".** Write "the exhibited minimizer's
   credit". CHARGE §3 permits other minimizers with credit `bF_{i+1}` (G=b²), and these need not divide `y_i`.
   Alternatively, prove uniqueness (e.g. `(F,V)` squarefree conditions).
2. **§0 Triage parenthetical.** "prescribed-prime partial transfer" does not describe §7. Suggested: "NULL (prescribed
   partial transfers; §7 power-credit partial chain)". STATUS delta none. At most a one-clause context mention under the
   FRONTIER §7 whole-debt item, if the orchestrator wants it.
3. **§7.2, "units mod m by size (the gaps … fixed)".** Replace this with the explicit chain
   `a≤2M^{.24875}<M^{.25}<q₁, 2q₁<b≤2M^{.74625}<M^{.75}<q₂`, and also state `2U<q₁` and `M^{.116}<q₁`. All three
   facts are used later.
4. **§7.2, (20) proof and "Why the inverse matters".**
   * Say "Cauchy–Schwarz with b as the outer variable".
   * Cite the rational Weil bound with its constant: Bombieri / Perel'muter, at most `4√q` here.
   * State the elementary CRT baseline `.4987` against the achieved `.5279` (and the method ceiling of about `.532`), so
     that "beats half-height" is read at its true size.
5. **§0 and §7.1 onset.** Add that §7 is vacuous unless `log p≳8·10⁶` (`p^{.02}≥L^{10⁴}`).
6. **§0 screens table.** Add "§7: b≡3 (4) split for −p, as in F1" (one clause).
7. **Optional.** Change `(log M)^3` to `(log M)^{5/2}`, since 3 is merely generous. "Classical prime-character estimates"
   in the §7 label duplicates "Dirichlet GRH"; say "GRH prime counts in progressions twisted by `(−p/·)`".

## 6. Triage

NULL (or BARRIER-SCOPED context at most). No CLAIMED proof, no refutation of master-file content, no STATUS change.
