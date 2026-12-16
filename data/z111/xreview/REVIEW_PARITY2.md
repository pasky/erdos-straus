# REVIEW_PARITY2 — second independent hostile audit of `notes/z111/PARITY.md` §9 onward

Reviewer: Claude (Opus), cross-lab to the Astra author. Independent of `REVIEW_PARITY.md` (not read).
Scope assigned: §9 (full same-type weak approximation for ternary representations) and everything after it, plus the
dependencies §3, §4 (one-factor minimality), §8.2 (peeling) insofar as §9 uses them. Older sections §§1–8 were not
re-audited except where §9 depends on them.
Live feedback: `campaign-z111/PARITY2.review` (timestamped).

## Pins reviewed

| pin | author SHA | sections | verdict |
|---|---|---|---|
| 5 | `bde8c75be9aa918edfec1c52e2c3af86d42d27a5` | new §9 | REVISE (minor; no fatal gap found) |
| 6 | `e0b0374402ea9ef101f3176e6700619084074972` | §9 edits, new §10 | REVISE (minor; scope of §10) |
| 7 | `46b34f7ccd39fdb3fa87d82660fe10a8f7bf8f6b` | §§0,9,10 precision; external Proposition | ACCEPT (internal PROVED, stated scope) |

Final author SHA (director closure 02:38 UTC, `PARITY.done`): **`46b34f7ccd39fdb3fa87d82660fe10a8f7bf8f6b`** (pin 7); no
later commits, solver worktree clean apart from `.pi/`.

**Final verdict on §§9–10 at 46b34f7c: ACCEPT as internal PROVED, with the scope written in its §0** (same type and odd
position only; no opposite type, nonsquare or ES; ordinary §10 consequence ineffective, outside check owed). Not an
unqualified promotion: see Outstanding issues.

## What §9 claims (my restatement)

Let R be a signed model of U, P an infinite prime `≡1 (8)` with a supplied triple `v₀·v₀=P`, and suppose the set 𝒮 of
ordinary primes `q≡1 (4)` with `−P` square mod q satisfies `#{q∈𝒮: q≤M}≥M^δ` for all large ordinary M (12). Then for
every ordinary ε>0, the shadows (real direction `st(v/√P)`, all r-adic remainders) of the triples
`v=Bv₀B̄/m`, `m=NB≡1 (4)`, `m≤P^ε` are dense in `S²×∏_r{w: w·w=P_r}`, restricted at 2 to the odd position and type
of `v₀`. At an all-squares prime (12) holds (QUAD §4 makes P a square mod every odd ordinary q).

Structure: (9.1) the closure Y of these shadows is closed under the ordinary "legal" q-moves for q∈𝒮 and contains a point
with an irrational ℓ-direction for some ℓ∈𝒮 (via the §8.2 peeling and powers of an infinite-order torus element);
(9.2) frame bundle X=Γ\(PGL₂(ℚ_ℓ)×Z) with T=right a=diag(ℓ,1) and commuting homeomorphisms T_q (left moves along the q-eigenline,
well defined because Z stores the q-direction); (9.3) exponentially many T_q images of one irrational point have distinct
long names (else a fixed rational axis commutes with the ℓ-direction) ⇒ positive topological entropy ⇒ positive-entropy
T-invariant measure; averaged over T_q boxes ⇒ μ invariant under T and all T_q with positive entropy; (14) entropy ≤
conditional entropy along U-orbits; (9.4) conditional measures ν_{x,k} on compact U_k-orbits are T_q-invariant and, by
positive entropy, non-concentrated at most scales; (9.5) Lindenstrauss-type shear between two T_q-images in a cluster
at a depth r controlled by the discriminant of B̄₁B₂ gives a limit pair z, zU(s), s≠0, with equal unit-ball conditionals ⇒
s-translation-invariance ⇒ an open unipotent piece in 𝒴; (9.6) T-expansion gives a full U-orbit; §4 one-factor
minimality, strong approximation and local transitivity (odd r; dyadic intertwiner within type) give everything.

## Step-by-step audit (pin 6 text)

* 9.1 — correct. Rationality at split r forces `r∤d`, `−d` split; D=s+tu primitive at r has unequal local eigenvalue
  valuations, hence infinite order; its powers act integrally; orbit closure at a non-parallel ℓ is uncountable, rational
  directions countable. Peeling (§8.2) only when every other split direction is parallel to u. Y now defined as the
  closure of the union over η<ε (fixes the move-closure gap P1 of pin 5).
* 9.2 — correct. Transitivity of Γ on vertices by Minkowski (Lipschitz covolume 1, ball volume 2π²ℓ^{2n}>16ℓ^{2n});
  vertex stabilizer V; T realizes the legal ℓ-move killing the second eigenline; T_q well defined (B′γB̄/q integral) and
  commuting up to V.
* 9.3 — correct. Same names on [−n,n] ⇒ relative matrix off-diagonals ≡0 mod ℓ^{n+b} ⇒ directions congruent. Collision
  ⇒ D_n=B̄₂B₁ diagonal mod ℓ^{n+b}, size ≤ℓ^{n/5}, so D_n, D_{n+1} commute exactly, one rational axis, and that axis
  commutes with the ℓ-direction (content loss ≤n/5 digits) — contradiction with irrationality. (14): ℬ = U_{−b}-orbits
  = (label, Z, normalized first column, det); 𝒫₁∨ℬ = U_{−b−1}-orbits; the coding bound and the generator equality
  (isometric extension over the name factor) are sound. Averaging: affinity + u.s.c. for the clopen 𝒫 + generator
  equality for T_q*μ.
* 9.4 — correct. p_{j+1}∘T=p_j; ∫−log p_{−b}=H(𝒫₁|ℬ)>0; frequency of the bad block (15) → 0 as L→∞ on the positive
  part (ergodic decomposition / Birkhoff); property 2 by reverse martingale with μ(K) close to 1.
* 9.5 — correct in substance. Key identity ν_{T_q x,k}=ν_{x,k} (T_q commutes with right U and preserves μ). Depth cap:
  the projective normalizer of h is an ℓ-adic unit, so v_ℓ(disc h)=v_ℓ(−4|Im B̄₁B₂|²)≤2N+log_ℓ4 ⇒ r≤N+2; H_j are
  groups with index ≤ℓ³; ≥δN/6 branching levels; ≤2ρ(N+2) excluded. Shear U(−t)hU(t) = [[1−ct, b′+(1−d)t−ct²],[c,d+ct]]
  (replayed symbolically); on a shell avoiding equal magnitudes |·|∈[ℓ^{−(4L+6)},1]. Equal ν_{·,0} at the two translates
  from the common parent; Lusin continuity passes to the limit pair.
* 9.6 — correct. φ:Λ\(SL₂(ℚ_ℓ)×K)→proj(X) well defined (Λ⊂Γ, trivial at retained levels), equivariant for gUg⁻¹ (a full
  unipotent subgroup, SL₂-conjugate to U); §4 minimality; ℓ-frames adjusted by diag(u,1); odd r: cyclic-basis conjugacy
  plus surjective unit norm; r=2: X=(P₂−wv)/(2P₂) and centralizer correction (replayed numerically, see below).
* 10 — the ultraproduct transfer is correct (Łoś with a rational cap test Ω′⊂Ω; (12) on [M₀,M₁], M₁→∞; constant
  pattern on a 𝒰-large set; RCF elimination for caps).

## Issues raised at pin 6 (all resolved at pin 7 unless noted)

* P2 (§9.5) stale sentence "The cluster starts together at level 1" contradicts the corrected "level tending to infinity";
  state M>4L+6 and the order of choices ρ,L,K,E,J → threshold M → N.
* P3 unit normalizer in the discriminant bound; P6 state the ordinary dynamical Proposition separately (closed
  move-invariant set with one irrational ℓ-direction point is everything of the type); P7 inputs list (§3.3, §4,
  ordinary prime count in 1 mod 4).
* S1 (§10, important for promotion): §10 yields an **ordinary-integer theorem** (every triple of every large ordinary prime
  p≡1 (8) passing a finite split test reaches every fixed same-type cap+congruence patch by one conjugation of norm
  ≤p^ε). §0 does not say so. It is a short-Hecke-orbit hitting statement in the Linnik/EMV/ELMV/Khayutin circle;
  correctness rests on the self-contained rigidity in §9.3–9.5; outside expert check and literature comparison are owed
  before any STATUS export as number theory. Label at most PROVED (internal).
* S2 "infinite prime missing (G)_b that has a triple" needs P≡1 (4) (then ≡1 (8) by the RISE n≡5 (8) exit).
* S3 the count in 1 mod 4 needs only Chebyshev-type bounds.

## Pin 7 check

P2 (level ⌊M/2⌋, M>4L+6, order of choices, δN/6−2ρ(N+2)>M+J+L+2), P3 (unit normalizer; disc = −4‖Im B̄₁B₂‖²),
P5 (1−μ(K)<a/20), P6 (external Proposition before §9.2, arbitrary local units, no nonstandard input), P7 (inputs), S1
(§0 Scope now states the ordinary ineffective §10 consequence and that an outside check is owed), S2 (P≡1 (4), RISE 5 mod 8
exit), S3: all fixed. Adversarial test of the Proposition: P_r≡1 for r≠ℓ, every non-ℓ component e₁, irrational
ℓ-direction; the orbit stays in the locus where all non-ℓ components equal one u′∈ℤ[1/ℓ]³∩S², whose closure is the whole
type-restricted product by strong approximation, so no conflict.

## Independent replay (reviewer scratch, outside repo)

`RPARITY2-scratch/chk1.py` (sympy, uv offline): shear and discriminant formulas; 2-adic intertwiner integrality,
intertwining and norm ≡1 (4) for all 32256 same-type pairs at 12 primes P≡1 (8) below 300; type/odd-position preservation
under all 14784 integral conjugations with NB≡1 (4), |B_i|≤3. These are sanity checks only; §9 is not numerical.

## Outstanding issues at the final SHA

* O1 (promotion gate). The rigidity step (§9.3–9.5) is a self-contained, compressed Lindenstrauss-type argument
  (positive entropy + commuting Hecke homeomorphisms T_q ⇒ invariant unipotent piece). I re-derived every step and found no
  gap, but it carries an ordinary-integer consequence (§10: for every ε, cap and modulus, every triple of every large prime
  p≡1 (8) passing a finite split test reaches every compatible same-type patch by one conjugation of norm ≤p^ε). Before
  any export of §10 as number theory (or as a headline), an outside dynamics/number-theory check and a literature/priority
  comparison (Linnik, Ellenberg–Michel–Venkatesh, Einsiedler–Lindenstrauss–Michel–Venkatesh, Lindenstrauss AQUE, Khayutin)
  are owed; §0 now says so. For the U statement (§9, triage BARRIER-BROAD) internal PROVED with two cross-lab reviews is
  the appropriate label.
* O2 (not re-audited here). §§1–8 except §3, §4 one-factor minimality and §8.2 as used; the z83 transfer machinery behind
  §8.2's bounded search; `RISE` §1 recipe in the §10 disjunction (read only for the P≡1 (4)/5 mod 8 exit).
* O3 (leads inventory, public `PARITY.leads`, archived). Promoted into the note: L3/L4 (§§1–6), L11 (§7), L13 (§8), L14
  (§9). Not in the note and not claimed anywhere: open ideas L1 (anomalous determinant lattice), L2 (variable conductor /
  2-torsion), L6 (vertical class groups), L7 (spinor constraints over real √P), L9 (effectivity of the moving weak
  approximation), L15 (dyadic roots of Hecke classes); retired assessments L5, L8, L10, L12 (with an unpinned scratch
  check mod 2^k, k=2,3,4), L16 (q²P lift toggles parity back). None is a result; L12/L16 are unreviewed scoped
  no-go assertions and must not be quoted as proved. No missed result found in `.leads` or `.live`.

## Coverage and limitations

Every §9/§10 step was re-derived by hand; no step was taken on trust from the author's replay notes. Not covered: §§1–8
other than §3, §4 one-factor minimality and §8.2 as used; the z83 transfer machinery; RISE §1 recipe details. No
literature/priority check (no network). The rigidity step is a compressed version of a deep known type of argument; I found
no gap but recommend an outside dynamics/number-theory check before promotion beyond internal PROVED, given §10's ordinary
consequence.
