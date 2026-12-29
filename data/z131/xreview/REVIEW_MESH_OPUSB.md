# Hostile cross-lab review B of z131 MESH at `dd56f954c` (Opus)

Reviewer: Claude Opus (side agent z131-rmeshb). Object: `notes/z131/MESH.md` at `dd56f954c`, the only lane file in
`a0563abc2..dd56f954c` belonging to MESH (no scripts or data). Author lab: Astra.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in the main deductions (1)–(5). All the fixes below are
about clarity, wording or scope. **Triage: NULL (partial descent input), agreed. STATUS delta: none, agreed.** Nothing here
is a claim about ES, and there is no CLAIMED proof.

## 1. Coverage

**Checked line by line by hand**:
* §1: parameters, M and the admissible deletions, the definitions of F, W, μ, ν, the arrival notion, D, I, H_a and Δ, and
  the interface (4).
* §2:
  * the q conditioning `Pq≡−1 mod 4g₀` and the split projection;
  * the t-lock density with `t≢−1 mod r|g₀`, and the parity of `(t+1)/4`;
  * the orientation and exclusion probabilities, the first and second moments of the number of usable t, and
    Cauchy–Schwarz;
  * the Fourier/CRT product, Erdős–Turán, Markov and the interval length;
  * integrality, the classes mod 4, `k<p`, `x₁=HV`, `(V,b)=1` and `gcd(u,x₁/G)=H/g₀`;
  * the CHARGE §3 lock inequalities at both levels: `R=g₀(Hb/g₀)²`, `U=Hb/g₀`, `D=H/g₀`, `W=b`. The worst left side is
    `64x²R²W⁴/k²≈p^{.1+.4+.2}`; level 0 gives `p^{.4}`;
  * the multiplicity count leading to (5), (6), and the Stirling bookkeeping, giving `Sw+O(w^.4)` and the final
    `g₀⁻¹exp(−w^.98−O(w^.4))`.
* §3: the CRT modulus size (`K L^S=10⁴w·L·e^{−w^.98}=o(L)`), Bonferroni, the derivation of (2) (exact Stirling
  identity), the second moment `∏(1+3λ_r)`, the tail bound `(2w)^k/k!` and the Cauchy–Schwarz ν-costs.
* §4 in full (the priority item, the growing pivot order):
  * the space count `(1+2^q)^{qN}`;
  * the preimage of dimension `d_i+1` and the injective coordinate rows;
  * `binom(m,j)≤exp(hwH_a(t))`, which is exact by homogeneity of the entropy;
  * the cofactor bound giving pivot intervals of length `≤2ℓ·d₁!≤2q!`;
  * Chebyshev on unit log intervals;
  * the constants `O(q²log q)=o(w)`;
  * the nonpivot padding to `exp(2w+o(w))`;
  * the telescoping `∑(i−1)h(d_i−d_{i+1})=h∑_{i≥2}d_i`;
  * the summation by parts `≤d₁Δ≤qΔ` (this uses `Δ≥0`, from `s=0`);
  * the constants `100ℓ+2=71.3<100`;
  * Markov at `exp(w(Δ+h+300/q))`, giving `exp(−200w)`;
  * the identity `H_a−1=D(t)−D(t−a)−D(a)`.
* §5: the selection of a profile, `I−Δ=o(1/log w)`, the decomposition of `I−Δ`, the inequality
  `D(a+y)≤D(2)+O(√D(y)+D(y))`, Cauchy–Schwarz, and the conclusion `L^{−D(2)}`.

**Replayed** (`uv`, `ulimit -v 2000000`, one process, each run under 90 s, scratch `mktemp -d` = `/tmp/meshrev0jTD`):
1. The identity `H_a(t)−1=D(t)−D(t−a)−D(a)` at 20,000 random `(a,t)`: maximum error 2e−14.
2. `sup (D(a+y)−D(2))/(√D(y)+D(y))` over the grid `a∈[.5,1]` (51 points), `y∈(0,50]` (20,000 points): 0.980. So the
   §5 inequality holds with constant ≈1. At `D(y)=0`, `D(a+1)≤D(2)` also holds.
3. `log binom(m,j) ≤ m log m − j log j − (m−j)log(m−j)` for all `1≤m<400`, `0≤j≤m`: no violations.
4. Nonsingular random {−1,0,1} matrices, d≤7, 4,000 tries each: the maximum absolute row sum of the inverse was 1, 2, 4,
   10, 30, 62, 175, always ≤ d!.
5. Constants: `100 ln2+2=71.31`, `D(2)=.38629`, `log((2e/100)^{100})=−291.2`. The relative Bonferroni remainder at
   `K=10⁴w` is `exp(−7.5·10⁴w)`.
6. The Fourier/CRT product formula on 300 random root sets `(v+Bz)²≡−4pg₀ mod m`, with p hard near 10⁵,
   `g₀∈{1,…,15}` squarefree, `B≤12`, 2–3 primes. The exact `|ĉ_i|` matched the full cosine product to 1.2e−12, and the
   note's bound without the q-factor was never violated.
7. Toy §2 algebra, 70 instances: hard p in `[10⁶,10⁸]`, random squarefree `g₀≤30`, `m=r₁r₂≡−1 mod 4g₀` split, prime t
   chosen as specified, `b<m/16`. All 69 instances with `k₁<p` passed every algebraic claim (`m|num`, `k₀,k₁≡3 mod 4`,
   `(H,x₀)=1`, `x₁=HV`, `(V,b)=1`, `gcd=H/g₀`, `g₀|x₁`, `k₁|p+4g₀u²`). The one failure was `k₁>p`, a toy-scale artifact
   (the real ranges have `b<m/16`, `Hb≪p^{.1}`).

   I also brute-forced the unrestricted minima at both toy levels. Both equalled the claimed debts in 40/70 instances.
   However, **none** of the 70 toy instances satisfies CHARGE (2), so this neither confirms nor refutes the lock. The lock
   is inherited and was reviewed earlier.

**Not checked**:
* GRH itself, and the quantitative GRH prime-in-progression inputs beyond the exponent bookkeeping;
* the proof of CHARGE §3, and DENSE/FLIP/COUNT. MESH re-proves what it uses and does not import their fixed-parameter
  conclusions; I confirmed it does not;
* any numerical realisation (no effective onset);
* downstream uses of (4), priority, and literature.

## 2. Findings on the priority items

**Δ and the growing pivot order (§4): sound.** Two dependences on q are new relative to FLIP §3.1, and both are handled
correctly:
* **The number of space sequences**, `exp(O(Nq²))=exp(O(w^.3))`.
* **The archimedean pivot cost.** An explicit Cramer/cofactor bound gives an interval of length `≤2ℓ d₁!`, so the
  constant is `(1+q!)^{q}=exp(O(w^.2 log w))`.

Both are `o(w)`, and the Markov loss `w(h+300/q)=O(w^.9)` is what (3) states. Two dependences are q-free: the matrix
count (through `binom^{d_i+1}`, not `2^{qm}`) and the CRT error (2^{100qw} matrices times p^{o(1)} lists, all absolute).
Also correct:
* The saving uses the lower log-height `L^{(i−1)h}` (not `L^{ih}`); this is exactly the source of the `−1` in
  `H_a−1` together with the uncharged first block `qh`.
* Relaxing the parallelotope to a product of coordinate intervals is legitimate. The note's phrase "arbitrary centers"
  covers it.

**Uniformity of the exceptional weighted costs (3): sound.** The exceptions are:
* the tail `∑m_i>100w` (μ ≪ L^{−291});
* the per-profile Markov sets (`exp(−200w)` times `exp(o(w))` profiles).

Both are converted to ν through one global second moment `L^{6+o(1)}`. All the bounds are uniform in `B≤L^.01`, v,
squarefree `g₀≤L`, the deletion set of reciprocal mass `≤w^.4`, and fixed C. (2) holds for **every** retained profile,
not only typical ones.

**Lower bound and applications (§2, §5, (4)): sound.** The g₀ loss enters only through `φ(4g₀)`. The t-density loss is
`≫1/w`, which is wasteful: `≫1/log w` is true, but the waste is harmless. The selection argument in §5 is correct and in
fact needs only `I−Δ=o(1)`. The worst case is the prefix-2 profile `t_i≈2` (`i≤s`), `t_i≈1` after it, on which
`I=Δ=shD(2)`. So `L^{−D(2)}` is the natural limit of this ledger, as the final paragraph says.

## 3. Required fixes (minor; by location)

1. **§1, the definition of `m_i`.** It says "distinct prime divisors of F in block i". It should say **M-primes** of F
   in block i, since blocks, λ_i and W live on M (which may have deletions). Otherwise (2) and the matrix columns of §4
   are mismatched.
2. **§3, the Bonferroni sentence** ("first omitted absolute sum … negligible on this scale"). State that the remainder
   `e_{K+1}≤(2w)^{K+1}/(K+1)!` multiplies the common listed product `∏λ_r`. Its size **relative** to `exp(−Sw)` is then
   `e^{w}(2ew/K)^K=exp(−≈7.5·10⁴w)`. As an absolute quantity it is **not** negligible against `exp(−wI(t))` for extreme
   retained profiles, where `wI` can reach `≈10 w log w`. Read literally, the current wording invites exactly that
   objection.
3. **§4, notation.** The moment order q clashes with the large prime q of §2. Rename it (e.g. `n`). Also state the
   interval length as `2ℓ·d₁!≤2q!`.
4. **(3), wording.** `Δ(t)≤I(t)` is unconditional (proved at the end of §4). Do not list it among the properties that
   hold "except for a set of ν-cost" `O(L^{−30})`.
5. **Interface (4), a falsifier sentence for downstream users.** A global unweighted deletion `μ(E)≤exp(−c d_*)` is
   **not** covered. The whole ν-mass may sit on prefix-2 profiles of μ-mass `L^{−D(2)S}`, and a set of that μ-size can
   carry all of `ν(A)`. Only ν-scale or profile-wise (relative to `exp(−wI(t))`) deletions are tolerated. The text
   implies this; say it explicitly.
6. **§0/§5, scope.** Add one clause stating that the unweighted bound `L^{−(2log2−1)−o(1)}` is weaker than the existing
   COUNT unweighted bounds (`L^{−.2222}` with `B|b`, `L^{−.16}` in classes). The arrival notions differ (here `a≈1`,
   growing N, a g₀ correction and deletion tolerance). The new content is the sub-logarithmic weighted share and its
   deletion interface, not a better count.
7. **Label inputs** (cosmetic): add partial summation, the binary-entropy bound and the cofactor/Cramer bound. They are
   elementary, but are listed elsewhere at this level of detail.
8. **Review line**: update it once reviews are integrated.

## 4. Stress points tried and why they hold

* **The CRT modulus with Bonferroni at order `10⁴w` over all of M.** It is `exp(O(wL^S))`, and `L^S=L e^{−w^.98}`, so
  the modulus is p^{o(1)} with room.
* **The first block.** It loses `log(Cw)+` deletions `≤w^.4` against `hw≍w^.9`. Both (5) and (6) absorb this, and the
  pivot cost there uses only `log r≥1`.
* **Even g₀ and `B` not coprime to v.** M-primes are odd, prime to `Bg₀` and `≠p`. The classes mod 4 hold since
  `p≡1 mod 8`, `t≡3 mod 8`, `m≡3 mod 4`. `(t+1)/4` is odd, so the prime `2|g₀` never conflicts with the lock exclusion.
* **The orientation choice at t.** One orientation always has m a unit. The joint events for `t≠t′` are `O(1/(tt′))`
  by CRT on the orientations alone, so the second moment of the number of usable t is `O(1)`.
* **The multiplicity of tuples `(P,q,b)`.** There are O(1) choices of q per b, and the P lie in one dyad
  `(32X/q,64X/q]`, hence `≤W(b)`. One t is kept per q.
* **Δ for profiles with a block `m_i=j`.** `H_a(a)=0`, and the binomial bound holds at `m=j`.
