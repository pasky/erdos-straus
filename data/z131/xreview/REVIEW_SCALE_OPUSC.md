# REVIEW_SCALE_OPUSC — independent hostile review of `notes/z131/SCALE.md`

Reviewer: Opus (Claude, cross-lab to the Astra author). Versions reviewed: `c525ff388` (full note) and the `2ea69e000` §2 clarification (diff read in full). In `a0563abc2..2ea69e000` the lane changed only `notes/z131/SCALE.md`. No scripts or data were committed, so nothing could be replayed from the lane.

**Verdict: ACCEPT-WITH-FIXES.** Triage NULL agreed. STATUS delta none agreed. No CLAIMED proof, no major flaw found, and nothing that warrants a downgrade below "PROVED rel. GRH + (1)". The fixes below concern the label, the references and the hypotheses of (1). None of them changes a deduction.

## 1. Coverage (what I checked and how)

| part | method | result |
|---|---|---|
| §1 statement and table, §0 scope | line by line against §§3–5 | consistent; scope honest (no unrestricted minima, no iteration, no ES) |
| §3 sign supplies (q, t, f), congruences mod 16, 3, q | by hand; independence of square classes −1, p, sqfree(N) | correct: `p≡1 mod 24` in all six Mordell classes gives `q≡3 mod 8`, `N≡1 (4)`, `N≡2 (3)`, `(−N/3)=(−N/q)=1` |
| §3 bank P (random draw, two forbidden patterns, union bound) | by hand | correct: per-draw ≤ .51 since `(·/s)`, `(·/s)χ` are nonprincipal and differ from the even-conductor `(−N/·)`; `exp(.01n)·2·.51ⁿ→0`; `P=exp(O(w⁴))=p^{o(1)}` (note: **not** `L^{O(1)}`) |
| §3 CRT prescriptions mod `M=9qtfP` and density | by hand, plus numerical index check (§3 below) | correct; orbit sizes `l^{2e}(1+1/l)`, 2-adic factor 3, total `[Γ:Γ₀(2M²)]` |
| §3 middle identity `p+4Ab²=(4A−1)k₁`, `x₁=qA`, `36\|b`, `f\|k₁`, `q∤b`; old level `x₀`, `d₀=(H,(t+1)/4)` | by hand and asserted in 144 toy instances | correct |
| §4 guards | by hand; brute-force minimum over `G∈{A,qA}`, both T, all u ≤ qb (all square roots mod composite k₁) in 144 toys | correct; no Type I lift and no `G=qA` lift ever occurred; min debt exactly b in all 144 (the Pell exception never fired at toy size, so that branch is hand-checked only) |
| §4 Pell deletion | by hand: `(qh)²−qjb²=q(jq−1)`, qj nonsquare, ≤τ² ideals × O(L) unit powers × q values of j | correct, `L^{O(1)}` deletions |
| §5 divisor moments (4) and the second moment for k | by hand (Landreau-type block lemma, `ρ(l^a)≤4l^{⌊a/2⌋}`, CRT with `(j,9P)=1`) | correct |
| §5 rank deletion | by hand: `(r/k)=χ(r)` by reciprocity, `k/h` nonsquare because some `χ(r)=−1`, `s≤√(8X)`, dyadic `2^{−⌊w^{1.5}⌋}` | correct; `2^{−(log L)^{1.5}}` beats every fixed log power |
| §5 final exit (g, z, Dirichlet a≤3, `G₂=ga²\|b`, credit `b(c,V)`, debt `<b`) | by hand plus 105 toy constructions with full assertions | correct; the a=3, 3\|k case needs no division by a (`4b²/(9g)` is integral), only k=3 is excluded, as stated |
| §2 Level/packet identification | by hand; numerical index, transitivity and equidistribution check | correct |
| §2 cusp and Eisenstein periods (2) | against BBK §§9.1–9.5, 10.1–10.2 text (Lemma 9.1, (9.2), (9.9), Lemmas 10.3, 10.5 and proofs) and MV Thm 1.1 text | plausible at careful-sketch level; see §2 below |
| §2 conductor (Hecke recurrence) | by hand: volcano counts, recurrence, Chebyshev bound | correct |
| §2 summation, elementary Weyl bound (`2ea69e000`) | by hand | correct in outline |

**Not checked:** the primary period formulas themselves (Waldspurger [Wa, Prop. 7], File–Martin–Pitale, Wu Prop. 2.23); Hoffstein–Lockhart and Goldfeld–Hoffstein–Lieman; Kim–Sarnak; the proof of MV Thm 1.1; the BBK §§3–4 and §7 alignment definitions beyond Lemma 9.1; the GRH prime-character estimate (taken as in SIGN §2); CHARGE §1 (elementary; I re-derived the instance only). I did no priority audit. No toy tests the asymptotic ranges (`Y=√p/L³⁰` etc. are vacuous at accessible p).

## 2. Dedicated spectral check of §2

**(a) Packet and level.** On primitive forms of determinant N, a split unit residue mod `l^e` is a single SL₂-orbit. The swap `x↔y` has determinant −1 and stabilises `2B₀xy`, so the GL-orbit equals the SL-orbit. The stabiliser is the diagonal torus, so the orbit has size `l^{3e}(1−l^{−2})/φ(l^e)=l^{2e}(1+1/l)=[Γ:Γ₀(l^{2e})]`. At 2, `Q≡(Hx+Cy)²`, and the zero line of Q mod 2 is exactly `𝔭₂Λ` (2 is ramified, and `v∈𝔭₂Λ ⇔ 2 | N(v)/N(Λ)`). It is therefore torus-stable, and the packet is aligned with index 3. Conjugation: `diag(M,1)·Γ₀(2M²)·diag(M,1)^{−1}` is `{b≡0 (M), c≡0 (2M)}`, as stated. The `2ea69e000` addition (`a≡2 mod 4` and odd B after the transformation, ideal `(J,−B+√−N)` of cyclic norm J, invertible since `(J,F)=1`) is correct. It places the packet exactly in BBK's setting: `J=Nr(𝔭₂∏𝔩^{2e})` for a primitive ideal, the ramified exponent is 1, and the split primes appear in one orientation. Lemma 9.1 covers this case.

**(b) Cusp forms.** BBK Lemma 10.3 is stated for a **maximal** order, any `N` coprime to `d_B=1`, and an implied constant `≪_ε D^{−1/4+ε}N^ε`. Its proof uses Siegel, Hoffstein–Lockhart, `I_∞=O(1)`, `I_p≤D_p^{−1/2}` at ramified p, and `I_p≪k` at split `p^k‖N` from matrix-coefficient decay with an exponent δ<1/2−7/64. None of these needs Ramanujan. The note's claim is correct, provided Kim–Sarnak, or any uniform θ<1/2, is used for the decay and for inserting the local L-factors at S. BBK's own sentence in the proof of 10.2 invokes Ramanujan there; `2ea69e000` rightly replaces it by Kim–Sarnak, since `(1+l^{θ−1/2})^{O(|S|)}=(JD₀)^{o(1)}`. With `L(1/2,σ×θ_E)=L(1/2,σ)L(1/2,σ⊗χ_{D₀})` (BBK Remark 10.1), convexity for the first factor and MV Thm 1.1 for the second give `W≪D₀^{−δ+ε}[J(2+|ν|)]^{O(1)}`. I checked MV Thm 1.1 in the supplied text (mv.txt ll. 73–76). It is `L(π,1/2)≪_F C(π)^{1/4−δ}` for **every** GL₁/GL₂ automorphic π with unitary central character, with δ absolute and the implied constant depending only on F=Q. So the bound is uniform in level, twist and spectral parameter, as needed. The conductor of `σ⊗χ_{D₀}` is `≪D₀²J(2+|ν|)²`: the odd primes of J are split and so prime to D₀, and at 2 the conductor is bounded.

**(c) Eisenstein.** The displayed BBK Lemma 10.5 carries a factor `exp(−π|t|/2)` that does not follow from the squared Wu/Hecke–Wielonsky formula they quote with `I_∞=O(1)`. That factor looks like a completed-versus-finite L-function slip. The `2ea69e000` caution is therefore **necessary and correct**: use only the squared formula, `|W(E)|²≪D₀^{−1/2+ε}|L(1/2+it,χ)L(1/2+it,χχ_{D₀})|²/|L(1+2it,χ²)|²`, with the 1-line lower bound and the pole at `χ²=1, t=0` giving a zero. MV GL₁ for the twist then yields polynomial dependence on t. This is a weakening of the BBK display, so it is safe whether or not the display is right.

**(d) Residual spectrum and summation.** On `Γ₀(J)` over Q the residual spectrum is the constants only (BBK §9.5, class number 1). The radial-kernel smoothing in `2ea69e000` avoids any pointwise spectral expansion. For tempered and complementary spherical functions `|ĥ|≤1`, and the limit holds because Φ̃ is continuous. Cauchy–Schwarz with `(1+Δ)^A` is valid. The Sobolev norms are `L^{O(A)}J^{−1/2}`: Re z varies on scale `L^{−30}` at height `L^{30}`, so `y²∂ₓ²` costs `L^{120}`. Plancherel covers the continuous part, and `|B_cont(J)|≤J^{O(1)}`. The elementary Weyl bound holds as written. In the cusps, Poincaré on a width-`≤J` circle with zero constant term gives `≤J²/T²·energy≤10^{−4}‖f‖²`. On the copies, cell means at side `c/(2+R)` give `O(c²)‖f‖²`. The number of cells is polynomial in J and R.

**(e) Conductor.** The volcano counts are standard. For `l∤f` there are `1+χ` neighbours at the same conductor; they are images under 𝔩 and 𝔩̄, which preserve the aligned packet because Pic acts on it. The other `l−χ` neighbours go down. At depth ≥1 there is one neighbour up and l down. The uniformity of the images follows from the unique-upward-edge bijection. The recurrence and the Chebyshev bound are correct: `|m_a/m_0|≤C(a+1)l^{−a(1/2−θ)}` with θ=7/64, and the a=1 ratio `(√lλ−(1+χ))/(l−χ)≈2l^{θ−1/2}` is consistent with this. Since `C^{ω(F)}=F^{o(1)}`, the result is `F^{−25/64+ε}`. `F` is odd and coprime to J, and D₀ is never −3 or −4 (D₀ even, N not a square), so the unit remark is vacuous. The combined saving is `N^{−min(δ₀,25/128)+o(1)}` even when D₀ is small.

**Numerical check of (1)'s normalisation** (scratch `mktemp -d`, numpy, <5 s, <1 GB). I enumerated all reduced primitive `[H,2B,C]`, `HC=B²+N`, for `N=2000000009` (h=48504):
* The number of residue triples seen mod 3, 9, 5, 11, 15 is 12, 108, 30, 132, 360, which equals `[Γ:Γ₀(2M²)]/3` exactly (transitivity and orbit size).
* The share of forms with H, C odd is 0.336, against the predicted 1/3.
* The mean per-triple count times index divided by h is 1.007.
* Restricted to `|Re z|≤1/4, Im z≥2`, the box fraction is 0.2384 against `3/(4π)=0.2387`, and the per-triple means divided by the prediction are 1.036, 1.036 and 1.04 for M = 15, 3, 5 (Poisson noise at about 11 per triple for M=15).

`N=8000000033` gives the same results at the split prime 3. This confirms the index, the measure normalisation and the joint (residue, position) density in (1). It cannot test uniformity in J or the error exponent.

**Spectral verdict:** (1) is a correct statement, with a correct careful-sketch proof assembled from standard inputs. Note what (1) is: an equidistribution theorem for aligned Heegner packets of a nonmaximal order on `X₀(J)` with `J=N^{o(1)}`. **BBK does not state it**, and nor does any other cited source. BBK supplies the squared period formulas and local bounds; MV supplies subconvexity. The label must say this (fix F1).

## 3. Toy replay of §§3–5 algebra

Script (scratch only): for 144 instances with `p≡{1,121,169,289,361,529} mod 840` prime, `p∈[3·10¹⁰,3·10¹²]`, I built q, f, t and a 1–3 prime bank as in §3 (actual signs), forms with `18P|B`, `q|C`, `4B²≡−q (f)`, `t|p+4H²`. Then I asserted:
* every identity of §3;
* the brute-force §4 minimum (all `u≤qb` via all square roots mod `k₁`): 144/144 equal b, and 0 forbidden lifts (Type I or `G=qA`);
* the §5 exit: 105 instances had full rank from the tiny bank and all passed `k₂|p+4G₂u²`, `G₂|x₂`, `b|credit`, `debt<b`; 39 lacked rank, which is expected with ≤3 bank primes and is the case the asymptotic deletion handles.

## 4. Required fixes (by location)

F1. **§0 Label.** Replace "PROVED relative to … BBK §§9–10 toric-period bounds, MV Thm 1.1, …" by: "PROVED rel. Dirichlet GRH and the CM count (1). (1) is derived in §2 at careful-sketch level (not quoted) from the squared Waldspurger formula [Waldspurger 1985 Prop. 7 / File–Martin–Pitale Thm 1.1], the squared Eisenstein period formula [Wu Prop. 2.23, via BBK proof of 10.5], local bounds from the proof of BBK Lemma 10.3, MV Thm 1.1, Kim–Sarnak, Hoffstein–Lockhart (+GHL), Siegel; specialist check owed." Keep "No effective onset" (Siegel/HL are ineffective).

F2. **§2 statement of (1).** List all hypotheses: N not a square (used for D₀≠−4 and the unit remark); `J=2M²=N^{o(1)}`, with M odd, every prime split for −N, and `(M,N)=1`; Φ supported in the open level-one domain with `O(log^{O(1)}N)` C^k norms; δ explicit, e.g. `δ=min(δ₀,25/128)−ε` with δ₀ from MV. Also say that δ₀ depends only on MV's absolute δ.

F3. **§2 Spectral saving.** Name the BBK hypotheses you inherit: maximal order, `(J,d_B)=1`, J the norm of a primitive ideal with ramified exponent ≤1, base point `g_f=e`. State that the identification in "Level" lands exactly there (as checked in §2(a) above). Keep the `2ea69e000` normalization caution, and state explicitly that the displayed exp-factor of BBK 10.5 is **not** used and is doubtful.

F4. **§2 Conductor.** State that the eigenvalue analysis applies to every vector of `B_σ(J)` and `B_cont(J)`, since all are `T_l` eigenvectors for `l∤J`. State that intermediate conductors f|F inherit the level-J orientation because `(F,J)=1`.

F5. **§3 Bank.** Write `P=exp(O(w⁴))=p^{o(1)}` next to (3) and in §2's `M=N^{o(1)}`. A reader might otherwise take `P L^{O(1)}` for a polylog.

F6. **§0 Result.** The phrase "without inflating either outgoing root by a period" is jargon. Say concretely: the outgoing roots H and b are lifts of size `<k/2` (`H<k₀/2`, `b<k₁/2`), not root-plus-multiples-of-k.

F7. **Review line.** Cite this file. Also note that no scripts or data accompany the note, so the replay here is reviewer-side only.

Optional: add a replay script (identities, the §4 brute guard, the §5 exit, the index check) under `scripts/`.

## 5. Challenges considered and dismissed

* *Is the middle guard vacuous, e.g. through other square roots of b² mod composite k₁?* No. A root `u<b` would force `k₁ | b²−u²∈(0,b²]`, which is impossible; larger roots cost debt ≥ b unless `d=q`, and that case is the Pell branch.
* *Can Type I occur at k₁ via `G=qA`?* No: at f both `−A` and `−qA` are nonsquares (`(p/f)=−1`, `(q/f)=(−1/f)=1`).
* *Does the rank argument need k/h coprime to h?* No; only nonsquareness matters, and that follows from one `χ(r)=−1`.
* *Is the error in (1) small enough against the main term?* Yes: the main term is `≍L^{−60}/[Γ:Γ₀(2M²)]=N^{−o(1)}` against an error of `N^{−δ+o(1)}`.
* *Does the deletion of bad k beat the count?* Yes, because GRH gives `h(−4N)≫√N/L^{O(1)}`; with only Siegel's bound, the `2^{−w^{1.5}}` deletion would **not** be dominated. GRH is therefore genuinely used here, as labeled.
* *Falsifiers F1–F4:* the screens are adequate. There are no restricted or composite predictions, and p prime is used in `(H,k₀)=1`, `(A,k₁)=1`, `(b,k₂)=1`.

## 6. Triage

NULL (pointwise partial descent), as proposed. Neither this review nor the toys support any STATUS change.
