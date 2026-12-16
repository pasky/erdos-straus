# z111 cross-lab hostile audit: SIGN (independent dyadic branches at a moving modulus)

Reviewer: RSIGN (Claude; author lane: director Astra). Single time-boxed audit, 01:39–01:52 UTC Dec 16 2026.
Reviewed pin: `9cf3d72ae78dc150f41419d54cadef3667e3ba51` on `campaign/z111-sign`, file `notes/z111/SIGN.md` (159 lines, the
only file in the commit). Base `0421c518db074e47580d6bcfcd2d5f2c0c8d274a`.

**Verdict: ACCEPT** at the stated label and scope (PROVED rel. the listed z110/z79/z83 inputs and classical theorems;
necessary conditions on a *hypothetical* all-squares prime P of a U-model; no ES, IE₁ or existence claim). No blocking
defect found. Five non-blocking clarifications (E1–E5) and one immediate sharpening (R1, reviewer-originated remark, a
corollary of the note's own theorem) are listed in §4. Nothing here is CLAIMED about ES.

## 1. What was checked and how

Paper replay of every step of §§1–5, read against the sources actually used on main: z110 `QUAD.md` §§10–11, 14–17, 19;
`FIBRES.md` §§1–6; `BRAUER.md` §§1, 2 (clopen partition), 7; `QUAD.md` §§3–4 (`P₂=1`); `RISE.md` Cor. 2.4 (definition of M). Those inputs were
taken as stated (their own reviews were **not** read or relied on; they are not re-audited here). No prior SIGN review,
no other worker's notes, no TOWER material was read; the Credit paragraph is therefore **not verified**.
Numeric sanity script (reviewer scratch `D/RSIGN-scratch/chk.py`, exact integers, <1 s): 799 random norms from
`ℚ(ζ_{2N})`, N=2..16, all positive with odd part `≡1 (2N)`; `Norm(c−ζ_{2^i})=c^{2^{i−1}}+1`; the `u_i` table and the
counts a, b of §4 for c=2,4,6, s≤4; Kurosh rank bookkeeping. These only test the ordinary ingredients, not the theorem.

## 2. Step-by-step findings (all OK unless marked)

**§1 branches.** `P₂=1` exactly means `P≡1` modulo `J=⋂2^jV`, so `S⊗Frac(D)=∏_{i≤s} Frac(D)(ζ_{2^i})` already over the
(possibly non-henselian) residue field of W, and each factor stays a field over `ℚ₂`: exactly s+1 maximal ideals of
`S⊗_A W`, degrees `1,1,2,…,2^{s−1}`. So `u_i` is well defined and multiplicative on W-units. D acts on the dyadic fibre
through χ, c has `χ(c)=−1`, so c fixes exactly the sheets ±1; hence the two real points are the two rational dyadic
sheets, and the Kummer character of t (trivial on the sheet `t↦1`) matches σ₀(positive root)↔H₀, σ₁↔H₁. Checked.
Kurosh: G=D*I with two factors, index k; D-orbits = s+1, I-orbits = 1 (Eisenstein/transitivity), free part of rank
`k−s−1` (0 at k=2, agreeing with QUAD §14). Cross-check by Euler characteristic: `χ(G)=−3/2`, so `d(H)=2+3k/2`, and the
sum over the listed factors (`H₀≅H₁≅D`, `H_i` free of rank `1+2^{i−2}` for i≥2, `⟨τ^k⟩`, free part) gives the same.
Kurosh fixes the factors only for *some* double-coset representatives; every later use (ρ, λ, the unions in (2),(3)) is
invariant under H-conjugation, so this is harmless.

**§2 Lemma (1).** ρ (= a∘χ on `H_i`, 0 on all other factors) is a well-defined character by the universal property and
is killed by N (exponent of `(ℤ/2N)^×` divides N). Descent hypotheses of BRAUER §7(1) at h=2: maximal ideals of
`R[1/2]` are (i) maximal ideals of A (S étale, adjusted argument a unit), (ii) `(P)` (class is Azumaya on the punctured
ring; its `H_P` specialization is a corestriction from the single field `H_P(P^{1/k})`, whose group lands in an
H-conjugate of the I-factor where ρ=0; filled by QUAD §10 — no étaleness of S at P needed), (iii) primes under (2)
not containing 2, whose local rings are localizations of W, where the **W-unit hypothesis** makes the class Azumaya.
So the W-unit hypothesis is used twice (descent and specialization); fine. At 2: base change of corestriction gives a
sum over the `L_j`; ρ pulls back to 0 for j≠i and to `a∘χ₂|Gal(L_i)` at i; the projection formula turns this into
`(a∘χ₂, Norm_{L_i/ℚ₂}δ_i z)` — norm, not degree multiple, as the note says. Real: only σ₀,σ₁ are real, their
involutions lie in H₀,H₁, so the contribution is `a(e_i(z))` (zero for i≥2). Sign conventions tested on rational
`−1, 2, ℓ`. (1) holds for every i including nonrational branches.

**§2 transfer (2).** Section of the finite étale `T/αT → S/α` is clopen, kernel is invertible with determinant norm
(α); T is a 2-cover of A so FIBRES §1 gives N-divisibility; the kernel contains the W-unit α, hence is the unit ideal
over the semilocal `T⊗W`, so b can be made a W-unit (E1). `u_i(z)` for `z=Norm_{T/S}b` is a product of local norms from
the fields M of `T⊗ℚ₂` over `L_i`; I rechecked the double-coset identification: the image of `Gal(M)` is
`H′∩h⁻¹H_ih` with h∈H (uses H′≤H), and a real place of T over σ_i gives `−1∈χ(H′∩h⁻¹H_ih)`. Functoriality of local
reciprocity gives odd parts in `χ₂(Gal M)`. Closedness lets one pass from "mod 2N for all N" to the closed subgroup. OK.

**§3 clopen reduction, (3).** `B=R/mR` may have non-maximal primes; the note's argument handles them correctly
(cover maximal ideals, generalizations follow; a clopen piece whose maximal points lie in an open O lies in O because O
is stable under generalization). (Sep)+CRT idempotents separating maximal ideals is the BRAUER §2 input. Sections over
the local rings spread and glue; Pic B=0 by the same partition. The limit V↓1: for fixed N the value sets are finite
and decreasing; the witness sets `{(x,h): x∈JV, h⁻¹xh∈H_i, χ(x)≡v}` are closed, nested and nonempty in compact H², and
`⋂JV=J`. So the union stabilizes at the union for J *before* generating — this is exactly what is needed, and I tested
the logic against the adversarial case `J=⟨g₀g₁⟩` (g_j∈H_j): there all intersections are trivial and (3) correctly
forces `u_i=1`, although λ(J) is nontrivial. Ordinary-prime consistency: for `S/(α)=𝔽_q`, (3) reproduces QUAD §15(1)
(one of the signed parts is 1, the other q).

**§3 (4) and independent axes.** λ is well defined (abelian pro-2 target); elements of H-conjugates of `H_i` map to
axis i; so the closed group λ(J) contains `u_i(α)e_i`. At a finite level C′ contains a product of a nontrivial cyclic
groups on distinct axes, so `dim Hom(C′,𝔽₂)≥a`. Reduction of the C-torsor to C′ uses the section for `J·ker`; the
monodromy over each `B_M` is the image of `π₁(B_M)` in C′ (path-independent since abelian), these generate C′, so the
pushout map is injective; Kummer with Pic B=0 and 2 invertible gives (4). OK, with no primality or common residue field.

**§3 prime case.** φ: H→F_{s+1} via `ℤ₂^×/±1≅ℤ₂` on each `H_i`; φ(J) closed in a free pro-2 group, hence free; its
abelian image contains b independent axis vectors, so `d(φ(J))≥b` (possibly infinite) and it surjects onto `F_b`.
`Gal(k)→J→φ(J)→F_b`. OK.

**§4.** `Norm(c−t)=c^k−P` (k even), `S/(c−t)=A/(P−c^k)=R/mR` (2P invertible mod m), m>0 infinite, odd, prime to P;
α is a W-unit because its norm is a V-unit. Signs: σ₀α<0, σ₁α>0. `u₀=1−c, u₁=1+c, u_i=1+c^{2^{i−1}}`: confirmed.
a=s+1 for all even c≥2; b=s+1 iff c≥4 (b=s at c=2). Both §0 assertions follow. Independent consistency: at c=2, s=1 the
note gives ≥4 classes modulo P−4, which is the statement already in QUAD §16 by a different argument. M of RISE
Cor. 2.4 indeed yields ≤2 unit squareclasses at odd primes, so "composite under M" is correct (M even gives the proper
divisor directly from three nonsquares a,b,ab).

**§5 signed splitting, noncoprime factors.** `S/(α)=R/mR` via `v↦−x/y`; `(α)=(α,d₊)(α,d₋)` checked locally: at a
maximal containing α the conjugate is a unit, `(α)=(m)`, and `(m,d₊)(m,d₋)=(d₊d₋)=(m)` needs only `d_±|m`, **not**
coprimality. `S/J_±=R/d_±`. `T₊=S[Z]/(Z^N−v)` and `T₋=S[Z]/(Z^N+v)` are both `A[Z]/(Z^{2N}−P)` with different
S-structures: connected 2-covers. Opposite branch: N even gives only complex places and `ℚ₂(ζ_{2N})`, so
`u₁(γ₊)≡u₀(γ₋)≡1`. Norm to A: `δ₀γ·δ₁γ=d_±·w₂^N·e₂` with `sign(e)=e₀e₁(γ)`, `odd(e₂)=sign(e)`; hence
`u₀u₁(γ_±)≡d_±`. Then (1) on `α/(γ₊γ₋)` gives `u₀(α)≡d₊`, `u₁(α)≡d₋ (2N)`, i.e. (5) with the signs as printed
(+↔d₊↔"−x/y is an N-th power"). Degenerate cases `d_±=1`, m=1 fine. Test: m=q², `d₊=d₋=q` forces `q≡1 (2N)`; both
sides agree with (14). The Example (prime m, ≤2 classes, `m₂≠1`) follows from FIBRES §6 as stated, and from (4)
without `m₂≠1`.

## 3. Scope, labels, what remains

Label and scope are accurate: everything is a necessary condition under the hypothesis that an all-squares prime
exists; no model, no prime modulus and no field of high rank is produced; s is an ordinary integer and the rank bound is
per (c,s), not uniform on one modulus (§4 says so). Not ES: no solution law, no contradiction — a contradiction would
need U to bound squareclasses of some `R/(P−c^k)` (e.g. M plus primality of one such modulus), which is not available.
The main theorem (1)–(4) does **not** use (F) or the detected-sign machinery of BRAUER §§3–5; it rests on QUAD §§10–11,
BRAUER §§2,7, FIBRES §§1–2 (Picard 2-divisibility; Gabber, Merkurjev) and classical pro-2 theory. Triage
BARRIER-SCOPED / STATUS delta none is conservative; no promotion is endorsed beyond that without the director's export
gate.

## 4. Non-blocking items

* E1 (§2 transfer). Say explicitly that the kernel ideal is the unit ideal over `T⊗W` because it contains the W-unit α;
  this is what permits making b a W-unit.
* E2 (§5). Say that w is a W-unit (W is a valuation ring and `w^N` is a unit), which licenses specializing
  `Norm γ=d w^N e` (cf. the warning in FIBRES §5).
* E3 (§0 vs §4). §0 states c≥4 for both assertions; §4 proves the squareclass bound for c≥2 and rank s (not s+1) for the
  free quotient at c=2. Consider stating both in §0.
* E4 (§5). `x₂±y₂` are already 2-adic units (their product is ±m₂), so `odd(·)` in (5) is redundant.
* E5 (§1). Note that Kurosh supplies the factors for suitable representatives and that all uses are H-conjugation
  invariant; and that the W-unit hypothesis is also used for the descent at primes under (2), not only for specializing.
* R1 (reviewer remark, immediate corollary, no new mathematics). The same modulus has several names: if `c=c₀^{2^j}` then
  `P−c^{2^s}=P−c₀^{2^{s+j}}`, so the theorem applied to `(c₀,s+j)` gives `≥2^{s+j+1}` classes (e.g. P−16 has ≥8, not just
  4), and prime-case rank `s+j+1` (c₀≥4) or `s+j` (c₀=2). The stated bound is sharpest for c not a perfect square.

## 5. Coverage and limitations

Independent coverage: full paper replay of SIGN §§1–5 and the exact-integer sanity script above; consistency tests
against ordinary primes, QUAD §15(1), QUAD §16 (P−4) and an adversarial non-axis J. Same-engine coverage: none.
Limitations: single reviewer, one pass of about 13 minutes with a short second look at the highest-risk steps (Lemma (1)
descent, the V↓1 limit, the axis argument); a proof this dense deserves a slower second reading before any promotion; z110/z79/z83 inputs and classical theorems (open-subgroup Kurosh for pro-2
products, freeness of closed subgroups of free pro-2 groups, local/global reciprocity, étale covering theory, Gabber,
Merkurjev) taken as stated; (Sep) not re-derived; Credit paragraph not verified; no Lean. The result is internal-review
only and not externally refereed.
