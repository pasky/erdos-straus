# Hostile cross-lab review: z135 STAND (Opus, of Astra work)

Target: `notes/z135/STAND.md` at 852a2f3f5 (135 lines, full pinned text, no supplements). Diff f5a0ead89..852a2f3f5
touches only `notes/z135/OFFSET.md` (332125421) and `notes/z135/STAND.md` (74433d5c6, 852a2f3f5). There are no
scripts or data. **OFFSET.md was not reviewed**; it is outside this task.

**Verdict: ACCEPT-WITH-FIXES.** Triage NULL agreed (a WAVES line only), and so is STATUS delta: none. I found no
mathematical error in §§1–5. No ES claim is made, and none follows. All fixes are about form, scope wording or
exposition.

## 1. What I checked line by line (by hand)

* **(1) identity.** Multiplying by pCh gives h+du+pv = h(1+Q) = 4Ch. ✓
* **Exit ⇔ uv|e** (with (du,v)=1, u<p): (v,h)=1, (u,h)=1 (r|u,h ⇒ r|pv, r≠p since u<p) and (v,d)=1. ✓
* **Sign paragraph.** For odd r|C, (r/Q) = (Q/r)(−1/r) = 1 since Q≡3 (4) and Q≡−1 (r). At 2 use Q≡7 (8). So (d/Q)=1, and
  −1 = χ(Q) = (p/Q) = −(uv/Q). This forces Q≡7 (8) or Q≡−1 (12), hence 2|e or 3|e when (d,6)=1. ✓ The positive-sign
  example C=(p+3)/4 checks out (χ(p+2)=χ(2)=1).
* **Constants.** I checked numerically at ε=.5,.3,.1,.01,.001: α<.36ε; j/(2j−½)−½ = 1/(8j−2) > 1/(8j); 22δ < 1/(32j³);
  ε−α−2δ > ε/2; 1−ε+2α−9δ < 1. ✓
* **§2 (supply).**
  * The lift of an equal-j-sum congruence to an equality uses 2j(2X)^{2j−1} = O_j(q^{1−1/(4j−1)}) < q. ✓
  * Equal multisets: multiply by the distinct-prime product and reduce mod r, using |a−b| ≤ j < r. ✓
  * Hölder/Jensen twice, then Cauchy plus orthogonality: Σ_z μ|μ̂(az)| ≤ √q Σμ². Then Σμ² ≤ μ(0) = E_j/N^{2j}. ✓
  * Exponent: |B|^{4j²} ≤ q^{½−j/(2j−½)+o(1)} ⇒ |B| ≤ q^{−1/(32j³)+o(1)}. ✓
  * Interval completion: the main term q^{−21δ}/L ≥ q^{−22δ} beats O(log q)·|B|. ✓
  * Excluded primes number O(j). Distinct primes below q have distinct inverses. q ∤ 4L, because q is odd (2 is a residue
    at p≡1 (8)) and L<q. ✓
* **§3 (dichotomy), the key lemma.**
  * q<√p: the argument from p = bq+r with χ(r) = χ(−bq) = −1 holds. ✓
  * Both coordinates of an obstruction are nonzero (each bound is <Q and (pd,Q)=1). ✓
  * Bounds: |r₀| ≤ 4q^{1−ε+6δ} and |s₀| ≤ 4q^{7δ} at Q₀ ≤ 4Lq. At the second label, |r| ≤ 4dq^{1−ε−16δ} and
    |s| ≤ 4dq^{−15δ}. ✓
  * Combining both congruences mod q gives d r s₀ ≡ r₀ s (s₀ is a unit). The size is ≪ q^{1−ε+2α−9δ} = o(q), so the
    congruence is an equality. (d,r₀)=1 by the choice R=r₀, so d|s with 0<|s|<d. Contradiction. ✓ This also holds when
    s=t (d=s²).
  * The multipliers m₀,m are <q, so χ(Q)=−1. Q₀ ≡ −1 (4L) gives L|e₀. ✓
  * Basis: λ > q^{5δ}D, λ² ≤ (2/√3)D, and the reduced second vector is O(D/λ). ✓
  * (3): Γ has index QM²/(M,Q), via Λ+MZ² of index (M,Q). Each of the (M,Q) cosets of MΛ has mesh O(Mq^{−5δ}) ≤ q^{−3δ}.
    ✓
* **§4.**
  * D′ = ABD (A,B are units mod Q since they divide e). λ′ ≥ λ. D′/λ′ ≤ q^{−4δ}. D′ ≪ q^{α+2δ−ε}. ✓
  * Shortening: rs ≤ λ′²X₁X₂/2 ≤ Q/√3. For the negative sign, the completion rz+sy=Q gives y ≤ r, 0 < z < Q/r, yz ≤ Q,
    and z/X₂ ≤ √2D′/λ′. ✓
  * Sifted supply. (7) holds by slicing: there are O(1+l/(rD′)) lines, an O(1/l) Riemann error, and l² ≪ rD′. ✓
  * Local densities: 2/r−1/r² for r∤Q (Λ surjects mod r), and 1/r on the line for r|Q (both coefficients are units). ✓
  * The block-Bonferroni lower bound is ΠS ≥ ΠU − Σ(U_i−L_i)Π_{i′≠i}U_{i′} by telescoping, with S ≤ U and U ≥ 0. ✓
  * log w ≤ Σ 2(K+i)2^{−i} log Z = (4K+4) log Z, so c = 1/(4K+4). ✓
  * The error q^{δ+o(1)}(1+1/λ′) is negligible against 1/(D′log²q), because q^δD′/λ′ ≤ q^{−3δ} and q^δD′ → 0. ✓
  * Large primes of CQ number O_ε(1). Common primes r>Z have r ≤ 2/λ′, at a cost O(1/(ZD′)+log q/λ′). ✓
  * I re-derived the lowest-terms claim (6) myself: (y, p(e/A)h) = 1 and (z, (C/B)h) = 1, using (yz,CQ)=1, (y,z)=1,
    B|e and A|e. (du,v)=1 also holds. ✓
* **§5.**
  * t v − u = Qw with w ≥ 0, (w,v)=1, and 0 < t/Q − w/v ≤ e/(Qv²) < 1/(2v²), so Legendre applies. ✓
  * For two candidates the determinant is a nonzero multiple of Q and > −e, hence ≥ Q. So both ratios are > Q/e ≥ 3d, and
    there are ≤ 1 + log e/log(3d) = O(1/α) = O_ε(1) candidates at d ≥ X² = q^α. ✓
  * The large supply has uv > UV/4 > e at both labels. ✓
  * L = lcm(1..J) ≈ q^{δ/2} ≤ q^δ. ✓

## 2. Independent replays

These were run in a mktemp scratch directory with uv, `ulimit -v 2000000`, one process, under 10 s. The script is a
throwaway; its content is summarised here.

* **F2/F4 controls.** For 241 (Q=11,h=22), 409 (Q=7,h=117) and 3361 (Q=11,u=5,h=306):
  * The identity is exact and p≡1 (8). χ(Q)=−1 in all three cases. The least nonresidues are 7, 7 and 11 respectively.
  * Payment holds at 241 and 409 and fails at 3361 (u=5 ∤ e=3).
  * 3361≡6 and 2521≡2 (mod 11), with χ(11)=−1 at both. None of (1,1),(3,1),(1,3) satisfies u+pv≡0 (11). ✓
* **§4 shortening lemma (a pure lattice statement).** I tested 8 497 random lattices {ay+bz≡0 (Q)}, with Q ≤ 2·10⁵,
  random X₁,X₂ and the hypotheses λ′<1, √2D′/λ′<1. A brute-force search found a positive (y,z) with y ≤ X₁, z ≤ X₂,
  yz ≤ Q in every case: **0 failures**.
* **§5 candidate structure.** On 3 000 random (d ≤ 40, e ≤ 400, p) I enumerated every (u,v) with (du,v)=1, uv ≤ e and
  du+pv≡0 (Q), 198 candidates in total. Every candidate is a convergent of t/Q, and every adjacent ratio is > Q/e:
  **0 violations**.

**Not checked:**
* I did not test the asymptotic theorem numerically. δ ≈ ε³/54000 makes this infeasible; the hand check covers it.
* I did not test the sieve constants K and c numerically.
* I did not search for priority on the §2 reciprocal-prime bilinear bound. It looks close to the Karatsuba /
  Bourgain–Garaev sums over inverses of primes; the note makes no priority claim.
* OFFSET.md was not reviewed.

## 3. Challenges (substance)

1. **Value relative to the trivial packet.** The product bound yz ≤ Q is no better than the trivial d=1, v=1 packet
   (u < Q), and the note admits this in §1. The only new content is the *shape* (both numerators below ℓ) and the §3
   dichotomy. §5 shows that the elementary exit is reached by neither:
   * the lifted label has only O_ε(1) primitive candidates;
   * the sifted supply has yz > e.

   So this is a well-built NULL. Calling it "pointwise partial" in the Triage line oversells it slightly.
2. **Scope of "uniform in p".** The theorem is non-vacuous only for primes with ℓ(p) ≥ ℓ₀(ε). This is a density-zero set
   (≈2^{−π(ℓ₀)}), though it is the hard regime. §0 should say so explicitly, so that "uniform in p" is not read as
   "all large p".
3. **§5 at the kept starting label.** If §3 keeps Q₀ (d₀=1), then Q/e ≈ 4 and the candidate count is O(log q), not
   O_ε(1). §5 does say "at the lifted coefficient", but the Theorem's label may be Q₀. Say which case §5 covers.
4. **F1–F4.** These are the campaign's template screens. They are fine as sanity controls but do not falsify anything
   specific to the dichotomy. A sharper falsifier would be a toy-parameter instance (moderate q, a fixed small "δ"
   exponent) in which both labels carry an obstruction. That would expose any slip in the equality step. Optional.

## 4. Required fixes (by location)

* **§0 Scope.** Add that the statement is vacuous unless ℓ(p) ≥ ℓ₀(ε) (a sparse set of p). Add that "product ≤ Q" is
  not better than the trivial d=1, v=1 packet (point to §1).
* **§0 Triage.** Use a plain `NULL`, and move the "pointwise partial…" prose to the Result or Scope.
* **§0 Review.** Cite this file.
* **Notation collisions.**
  * In §§2–3, s is both a prime factor of d=st and the obstruction coordinate. "d|s, impossible" reads ambiguously.
    Rename the primes (e.g. d=σ τ) or the obstruction coordinates.
  * In §4, r is a prime, a sublattice index and a coordinate.
  * t is a prime in §2 and t=[−p/d]_Q in §5.
* **§5.** State explicitly that the O_ε(1) bound applies only when §3 selected the lifted label, and give the O(log q)
  bound for Q₀.
* **F4.** ★ is undefined in the note. Point to FRONTIER §2.1 (or VEER).
* **F3.** Say what "composite zeros such as 4545" refers to (FRONTIER CONV-II/U_II), or drop it.
* **Optional.** In §2, add a sentence noting that the bilinear inverse-prime bound is standard in spirit (Karatsuba-type),
  to pre-empt priority questions.

## 5. Triage and propagation

* NULL → `WAVES.md` line only. STATUS delta: none. No FRONTIER §3/§6 entry is required.
* If anything is promoted, the §3 two-label dichotomy could at most be a METHOD-CX/BARRIER-SCOPED one-liner. It is not a
  barrier, so I recommend against it.
* Labels: PROVED (internal) is appropriate for §§1–5 as written. The dependency list should also name Gauss/Hermite
  lattice reduction and the Bonferroni sieve.
