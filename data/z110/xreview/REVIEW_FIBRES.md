# REVIEW_FIBRES — independent hostile audit of `notes/z110/FIBRES.md`

Reviewer: Claude (Opus-lab), cross-lab to the author (Astra). Branch `side-agent/z110-rfibres`. 15 Dec 2026, 21:38–21:53 UTC.
Other reviewers' notes were not read. No new mathematics is originated here; this is a check of the author's proof.

## 0. Verdict

**ACCEPT (proof audit), relative to the stated inputs. No MUST-fix. Seven SHOULD-fix wording/citation items (§5 below).**

**Update:** a third pin `859cf02ea26f8325298e9d1b57b2f672e1dcd1ee` was audited afterwards; see §7 (ACCEPT, final reviewed pin).

| Pin | Covered | Verdict |
|---|---|---|
| `d5ebfc9a0a3f244f67b6283eb5ae96f5e84842b2` | §§0–4, full | ACCEPT rel. inputs |
| `58eb75d797083d50430307665a821af18655bf6d` (cumulative, final reviewed pin) | §0 label/STATUS-delta edits and new §5, full; diff confirmed to leave §§1–4 unchanged | ACCEPT rel. inputs |

Ancestry `8167c131b → d5ebfc9a0 → 58eb75d79` verified. Scoped diff from base: only `notes/z110/FIBRES.md` (one file, no
scripts, no data). `git diff --check` clean on both commits.

**Scope of what is accepted.** Everything is conditional on a *hypothetical* odd prime P of a signed U-model at which all
units are squares. Nothing here decides ES, existence of nonsquares, or existence/non-existence of such a P. No
contradiction is derived and none is claimed; I found none either.

**What "rel. inputs" means for this report** (independent vs. trusted):
* *Independently re-derived by me, line by line:* all of FIBRES §§2–5; and, of the inputs, the QUAD §10 local convention
  and pole-filling argument, the QUAD §11 unit/generator calculation, the lifting induction giving the free product from
  H²-detection, and the "H contains a conjugate of c₀" compactness argument; the definitions of V, L and J in BRAUER §§3–4
  as used; the hypothesis-matching for BRAUER §7(1),(2) with `L=ℚ, h=2`.
* *Trusted, not re-audited here:* BRAUER §§1–2 (LLL rigidity, `Br(R)=0`, gluing (A)) and the internals of §7 descent;
  `z109/MODEL.md` §5 with `z108/COMPLEX.md` §2 (ES answer ⇒ (G)); QUAD §11's torsor argument that a split crossed product
  kills the pro-2 obstruction (I checked instead the equivalent standard route: inflation `H²(G,𝔽₂)→H²(π₁,𝔽₂)` is
  injective because the kernel N of `π₁→G` has `Hom(N,𝔽₂)=0`, then Kummer and `Pic A=0`).
* *Classical theorems used as cited, applicability checked (§3):* Gabber `Br=Br′`, Merkurjev, Binz–Neukirch–Wenzel
  open-subgroup Kurosh theorem for free pro-p products and cohomology of free pro-p products, Witt residue sequence for
  a complete DVR, local class field theory for `ℚ₂(ζ_{2^n})`.

**Dependency caveat (for the orchestrator).** The QUAD note at input pin `fb32767b7` lists reviews only through §9; FIBRES
rests on its §§10–11. The PROVED label of FIBRES is no stronger than the review status of QUAD §§10–11 at that exact pin,
and QUAD is reported as still being edited. Keep the pin, or recheck the used passages if it moves.

## 1. Statement check (quantifiers)

* Part 1: for every open subgroup U′ of `G=π₁(X)(2)`, the corresponding connected cover `Y=Spec B` has `Pic(B)/2=0`. ✔.
* Part 2: hypotheses are (i) q an odd prime element not associate to P, (ii) exactly two unit squareclasses in `k=R/qR`,
  (iii) **existence** of one BRAUER §§3–4 expansion J and one a with `J(a,q)=−1`. The proof uses exactly that one
  expansion. (iii) is correctly said not to follow from existence of a nonsquare. Sufficient conditions listed (q
  ordinary; `q≢1 (8)`; ES(q)) check out against BRAUER §4 (supplements; ordinary Jacobi recovered) and BRAUER §5 / z109 §5
  (trusted). Conclusion `D⊆gHg⁻¹`, one g for the whole procyclic D. ✔.
* Part 3 and §5: fixed ordinary r, uniformly in nonstandard q resp. d. In §5, d is positive, odd, coprime to P, z∈R; no
  primality or factorisation of d. ✔.

## 2. Proof audit

### §2 (Picard groups; the cohomological comparison) — correct
1. `H²_et(X,𝔽₂)` is detected at the given real closure. Kummer with `Pic A=0` (A Bézout) and Gabber give `Br(A)[2]`
   Azumaya. `Br(H_P)[2]=0`: residue field quadratically closed of characteristic 0, so squareclasses of `H_P` are
   `{1,π}`, `−1` a square, all symbols vanish, Merkurjev (also directly from the Witt sequence). Filling at P is
   legitimate (2 is a unit of `R_(P)`, so `A→W_P`). Hypothesis of BRAUER §7(1) with `h=2`: a maximal ideal of `R[1/2]`
   either contains P, hence is `PR` (filled), or has local ring a localization of A — including the non-closed-in-R
   primes under `2R` such as `J₂∩R`, which I checked separately. The rational algebra is split at each odd ordinary ℓ
   (comparison via a spread-out model and injectivity over `R[1/2N]`, then `W_ℓ→ℚ_ℓ`), and at ∞ if the real class
   vanishes; reciprocity kills the invariant at 2. ✔
2. Degrees 0,1: an M-torsor gives `π₁→M⋊Q` with Q a finite 2-group, which factors through G. ✔
3. Trivial module, degree 2: both sides inject into `H²(C₂)=𝔽₂` compatibly and `χ_{−1}²` is nonzero on both. ✔
   Degree 3 injective: `H³(G)→H³(⟨c₀⟩)` is an isomorphism for the free pro-2 product and factors through étale
   cohomology of X. ✔
4. Dévissage: with `0→𝔽₂→M→M″→0` the four-lemma on `H¹(M″)→H²(𝔽₂)→H²(M)→H²(M″)→H³(𝔽₂)` needs: epi, iso, (target), iso
   (induction), mono. Exactly what is available. ✔ No asphericity is used.
5. Shapiro/pushforward: `f_*𝔽₂` is the sheaf of `𝔽₂[G/U′]`, `f_*` exact, so `H²_et(Y,𝔽₂)=H²(U′,𝔽₂)`. Restriction to the
   real point corresponds, via Mackey, to restriction to `g⁻¹⟨c₀⟩g∩U′` over `⟨c₀⟩\G/U′`; these represent every
   U′-class of conjugates of `c₀` in U′, and free orbits contribute 0. Kurosh for open U′: `U′=(*C₂'s)*free`, so `H²(U′)`
   is detected there. Kummer image of `Pic(B)/2` dies at every field point. ✔
   Only Gabber on X is needed, not on Y. ✔

### §3 (one prime of a cover) — correct
* λ=(q,e) is invertible (locally `qB_λ` at λ, unit elsewhere); B is a normal domain. `λ=(β)J²` by part 1. ✔
* C=cor(ψ,β) extends at every maximal of R other than `qR`: semilocal principalisation off `2,P,q`; over `W₂`, `W_P`
  the parameter is a unit (q is a unit there), the specialised class vanishes (dyadic: by hypothesis on ψ, factor by
  factor, corestriction commutes with base change; P: `Br(H_P)[2]=0`), so both poles fill. ✔
* Real splitting: "ψ splits on every dyadic point" ⇔ ψ vanishes on `U′∩gHg⁻¹` for all g (stabilisers; `Gal(ℚ₂)↠H`);
  every conjugate of `c₀` in U′ lies in such an intersection because H contains a conjugate of `c₀`. ✔
* Residue at q: over `D̂_q`, B becomes a product of unramified DVRs indexed by the factors of `B/qB`; the adjusted
  parameter has valuation 1 on the chosen degree-one factor and 0 elsewhere, so `∂C=ψ(λ)`. With two squareclasses and
  `ψ(λ)≠0` this is the class of a. `C−(a,q)` has zero residue, comes from `Br(k)[2]`, lifts to `R_(q)` by symbols, and
  the remainder fills. Hence `[C]=[(a,q)]_{V(q)}` in BRAUER's V; `L=0` on the left (real-split, diagonal), `L=1` on the
  right. Contradiction. ✔ The argument genuinely needs the *detected* sign: without it the same computation only shows
  `J(·,q)≡1` in every expansion.

### §4 (single conjugate; part 3) — correct
Procyclic D from Frattini rank one; the union of conjugates of H is compact; in a finite quotient the index-2 character
of `⟨ḡ⟩` kills every `⟨ḡ⟩∩γH̄γ⁻¹` (else it would contain ḡ); pull back and apply §3. ✔ `D⊆gHg⁻¹` then moves H-fixed
cosets to D-fixed cosets. `T^m=P` is finite étale with 2-group closure, has the dyadic point `T=1` because `P↦1` in
`ℚ₂`; so P is a `2^r`-th power mod q; with `q|P+1`, QUAD §3 gives `q≡1 (2^{r+1})`. ✔

### §5 (all odd divisors; new at `58eb75d79`) — correct
* `T^N+P` is Eisenstein at the prime element P over the normal GCD domain R; B is a connected 2-cover. ✔
* `I=(d,T−z)`: `B/I=A/dA`; locally at a maximal above I, `T^N−z^N=(T−z)S` with `S≡Nz^{N−1}` a unit (z is a unit mod d
  since P is), and `T^N−z^N=−(z^N+P)∈dB`; so `I` is locally `(d)`. Index determinant in the basis `1,T^i−z^i` is d. ✔
* `Pic(B)/2=0` ⇒ N-divisible, so `I=(β)J^N`; `Norm(β)w^N=du`, `u=±2^aP^b`; `u>0` because `E⊗K^rc` is a product of
  copies of `K^rc(i)`, N is even and `d>0`. The sign matters and is handled. ✔
* Over `W=R_(2)[1/2]`: `βγ^N`, `Norm(γ)/w`, d, u are all units, so the identity specialises to `ℚ₂` legitimately.
  `B⊗ℚ₂=ℚ₂(ζ_{2N})` (`P↦1`). Norm group `2^ℤ×(1+2Nℤ₂)` (`2N≥4`); unit N-th powers are `1 mod 4N`; `u↦2^a`. Hence
  `d≡1 (2N)`. ✔ `N=2` agrees with the Jacobi computation. `d|P+1`: take `z=1`. ✔

## 3. Applicability of classical inputs (attacked specifically)
* **Non-Noetherian base.** A is not Noetherian. Gabber's theorem in the de Jong form (quasi-compact separated with an
  ample invertible sheaf; in particular any affine scheme) has no Noetherian hypothesis; the Galois-category theory of
  finite étale covers needs only a connected scheme; étale over normal is normal, and a connected normal ring with
  finitely many minimal primes (here: those of `B⊗K`) is a domain. All fine, but see S4.
* **Merkurjev** is applied only to fields of characteristic ≠2 (`H_P`; `k=R/qR`, q odd). ✔
* **Witt residue sequence** is used for 2-torsion over a complete DVR of residue characteristic ≠2. ✔
* **Kurosh / free-product cohomology** is used only for *open* subgroups and `𝔽₂` coefficients. ✔
* **Ramification.** ψ and B are étale over A, so the only possible poles of C are `2,P` (filled) and q (computed);
  β contributes only at λ after the square adjustment. I looked for a missed pole at non-maximal primes and at the
  primes below `2R`, `PR`: none, since BRAUER's V runs over maximal ideals of R and the punctured rings `W_t` are
  localizations of A.

## 4. Falsification attempts and consistency checks (all passed)
* Abelianised shadow of part 2: `χ_P(D)=0`, i.e. P is a square mod q. Independently true under (ii),(iii): `J(P,q)=J(q,P)=1`
  by reciprocity, and a nonsquare unit would have sign `J(a,q)=−1`.
* Dihedral quotient of QUAD §13: part 2 predicts ordinary Frobenius is trivial or an *even* reflection; matches QUAD §13
  (split case trivial; parity is `χ_P`).
* Quotient `G→ℤ₂` through τ: part 2 says ordinary q are "`2^j`-th powers mod P" in the cover sense — consistent with
  all-squares at P; no contradiction arises (no Chebotarev in the model), as the note's Limit says.
* Part 3 / §5 at *ordinary* moduli must be compatible with QUAD §4 (P has odd order mod d). By hand for prime ℓ:
  `z^N≡−P` solvable ⇔ `2N | ℓ−1`. Machine replay (my own script, scratch `RFIBRES-scratch/consist.py`, plain Python):
  all odd `d<700`, all residues of odd order, `N∈{2,…,32}`: 4599 solvable cases, 0 violations. A first run to `d<3000`
  produced no output within its 300 s limit and was not repeated at that size. This is a necessary-consistency test
  only; it is independent of the author (the note has no computation) but says nothing about nonstandard d.
* No ordinary odd prime divides `P+1` (order 2) — consistent with §5.
* Classical analogue: H matches `G_{ℚ,{2,∞}}(2)=C₂*ℤ₂` with surjective dyadic decomposition group.

## 5. Requested fixes (all SHOULD, none blocks the label)
* **S1.** State `q>0` (J is defined at positive odd moduli) and "not associate to P".
* **S2.** §5 "By §2 take `I=(β)J^N`": add that `Pic(B)/2=0` gives 2-divisibility, hence N-divisibility.
* **S3.** Say that the proofs of parts 2–3 use only: H is the closed dyadic image and contains a conjugate of `c₀`. The
  shape `H=C₂*ℤ₂` (QUAD §11 "Dyadic factor") is needed only for the displayed description. This narrows the dependency.
* **S4.** Add one clause that Gabber, `π₁` and "connected finite étale over a normal domain is a normal domain" are used
  for a non-Noetherian ring and hold there.
* **S5.** §4: the fact `2^r | P−1` is QUAD **§4**; QUAD §3 is the root-of-`−1` implication. Fix the citation.
* **S6.** Record in §0 that QUAD §§10–11 at `fb32767b7` are an input whose own review pointer is not in the QUAD header at
  that pin (see dependency caveat above).
* **S7.** Scope honesty: for *ordinary* q, part 3's power statement is already QUAD §4; say so next to it (the Boundary
  paragraph does this only for §5). The new content is part 2 in the full group, nonstandard q under (ii),(iii), and §5.

Non-blocking remark on triage: this is a necessary condition on a hypothetical countermodel rather than a no-go for a
proof class; whether BARRIER-BROAD or a compression into the QUAD line fits is the orchestrator's call. The proposed
STATUS delta text is accurate as worded, provided "at a hypothetical all-squares odd prime P of a U-model" is kept.

## 6. Coverage statement
Reviewed: full text of FIBRES at both pins; QUAD `fb32767b7` §§0,3,4,10–13; BRAUER `03abc1e43` §§0–5,7; z109 MODEL §5.
Not reviewed: any other z110 note, any other reviewer's report, QUAD §§5–9, BRAUER §§6,8–10. No Lean. No further pins
exist at the time of writing; later changes to FIBRES are not covered.

---

## 7. Addendum — third pin `859cf02ea26f8325298e9d1b57b2f672e1dcd1ee` (audit 21:59–22:02 UTC)

**Verdict: ACCEPT (proof audit) rel. the same inputs. No MUST-fix. Two new SHOULD (S8, S9); S6 only partly closable by me.**
This is now the final reviewed pin and supersedes the table in §0. Ancestry `58eb75d79 → 859cf02ea` verified; the diff
touches only `notes/z110/FIBRES.md` (+31/−9); `git diff --check` clean. Reviewed as a diff against my accepted pin:
§0 edits, the S1–S7 clarifications in §§0,1,3,4,5, and the new §6. Unchanged text was not re-audited.

### 7.1 Disposition of S1–S7
| Item | Status |
|---|---|
| S1 (`q>0`) | fixed in §1. |
| S2 (N-divisibility) | fixed in §5. |
| S3 (what §§3–4 need of H) | fixed in §4, correctly scoped to §§3–4. But see S8: the new §6 corollary does need more. |
| S4 (non-Noetherian) | fixed. The new direct argument in §3 is correct: generic idempotents ε are integral, `Tr(εb)` is integral over A and in K, hence in A, so ε lies in the trace dual, which is B because the pairing is perfect; connectedness then makes `B⊗K` a field and B a domain. The same argument gives normality. |
| S5 (citation) | fixed (`QUAD §§3–4`). |
| S6 (review status of QUAD §§10–11) | a pointer to `REVIEW_QUAD{,2}.md` was added. **I did not open those reports** (my instructions forbid reading other reviewers' notes), so I cannot confirm that they cover §§10–11 at `fb32767b7`; at that pin QUAD's own header says "both through §9". The orchestrator should confirm this before export. |
| S7 (ordinary q already in QUAD §4) | fixed in §4. Cosmetic: the two inserted sentences now sit between the construction of the component and "Thus P has an m-th root", which breaks the flow. |

The label lost "independent audit pending". That is acceptable for the text covered by this report up to this pin.

### 7.2 New §6, statement (6) — correct
Claim: for **every** positive odd prime element `q≠P`, `q₂` lies in the closed subgroup of `ℤ₂×` generated by
`⋃_g χ(D∩gHg⁻¹)`. No squareclass or sign hypothesis; the proof uses none. Checked step by step:
1. *Kernel ideal.* For a 2-cover B and an A-algebra map `B→A/dA` (d positive, odd, coprime to P), `B/dB` is finite étale
   over `A/dA` and a section of a finite étale map is an open and closed immersion, so `B/dB=A/dA×B′`. Hence the kernel
   I is `(d,e)`, locally `(d)` along the section and the unit ideal elsewhere, so invertible; its index determinant is
   d by the unit-pivot reduction. ✔ (d need not be prime.)
2. *Norm identity.* `I=(β)J^N`, `Norm(β)w^N=du`, `u=±2^aP^b`. A negative sign forces a real factor of `E⊗K^rc`, i.e. a
   conjugate of `c₀` in U′; it lies in some `U′∩gHg⁻¹` (H contains a conjugate of `c₀`) and has `χ=−1`. ✔
3. *Dyadic side.* Over `R_(2)[1/2]` all terms are units, so the identity specialises. `B⊗ℚ₂=∏L_j` over `H\G/U′`. For a
   finite `L/ℚ₂`, the unit part of any norm lies in `χ₂(Gal_L)`: functoriality of the reciprocity map plus the explicit
   action on 2-power roots of unity (2 acts trivially, a unit u by `u^{∓1}`). I spot-checked this on `ℚ₂(i)`, `ℚ₂(√2)`,
   `ℚ₂(√−2)`, `ℚ₂(√5)`, `ℚ₂(√3)`. `χ₂(Gal_{L_j})=χ(U′∩gHg⁻¹)` by the stabiliser description (`Gal(ℚ₂)↠H`, χ is
   conjugation invariant). Unit N-th powers are `1 mod 4N`. Hence `d₂ mod 2N ∈ ⟨⋃_g χ(U′∩gHg⁻¹)⟩ mod 2N`. ✔
4. *Limit `U′=DV`.* The sets `S_V=⋃_g χ(DV∩gHg⁻¹) mod 2N` are finite and decreasing; for s in all of them the closed sets
   `{(x,g): x∈DV, g⁻¹xg∈H, χ(x)≡s}` are nonempty and nested in compact `G×G`, so a common point has `x∈⋂DV=D`. Thus
   `S_V=S_D` for small V, and generation commutes with reduction mod `2N`. Varying r gives (6). ✔ The sign case passes
   through the same limit (`−1∈S_V` for all V gives `−1∈S_D`).

Consistency: (6) refines the elementary fact `q₂∈χ(D)` obtainable from QUAD §§2–4 (if k contains the order
`ℤ[ζ_{2^n}]^S` then `q mod 2^n∈S`). For ordinary q it is trivially true (`χ(Frob_q)=q`). For `q|P+1` it agrees with §5.
In the genuine classical analogue `G_{ℚ,{2,∞}}(2)=C₂*ℤ₂=H` (odd class numbers in 2-towers unramified outside 2) the
same chain of steps is a correct proof of `d | z^N+1 ⇒ d≡1 (2N)`, so the mechanism does not prove too much there.

### 7.3 Abelian-image corollary — correct, with a dependency to state (S8)
If `q₂≠1` then some `D∩gHg⁻¹` contains `h≠1`; for abelian D every `x∈D` has `h∈gHg⁻¹∩x(gHg⁻¹)x⁻¹`, and malnormality
gives `x∈gHg⁻¹`. ✔ Malnormality of a free factor of a free pro-p product is standard (Herfort–Ribes; Ribes–Zalesskii,
*Profinite Groups*, Thm 9.1.12). It applies because `G=H*⟨τ⟩`, i.e. because H is generated by c and x and c can replace
`c₀` in the presentation (QUAD §11 "Dyadic factor"). So, unlike §§3–4, this corollary **does** use the displayed
presentation of H. Together with part 2 this gives, for q with two unit squareclasses: either `D⊆gHg⁻¹`, or D meets
every conjugate of H trivially and `q≡1` at every ordinary dyadic precision with no detected negative sign.

### 7.4 Divisors of `P^m+1` — correct
`z^N≡−P^m (d) ⇒ d≡1 (2N)` for fixed ordinary `m≥1`: `A[T]/(T^N+P^m)` is finite étale with 2-group closure, the §5
kernel/norm computation is unchanged in the power basis, `T^N+P^m` has no real root (`P^m>0`, N even) so `u>0`, and
`P^m↦1` in `ℚ₂`. ✔ `d | P^m+1`: take `z=1`. Consistent with QUAD §4 at ordinary d (`P^m` has odd order, so my earlier
replay over all odd-order residues already covers it; no new computation was run). The §0 Result and STATUS-delta
sentences match what is proved; m is external, as the note says.
*Remark (S9).* The algebra is in fact always connected: a monic factorisation over K has coefficients in A (normal) and
would specialise to a factorisation of the irreducible `T^N+1` over `ℚ₂`. Equivalently, a product of two or more
components could not specialise to a field. "Possibly disconnected" is harmless but can be deleted.

### 7.5 New SHOULD items
* **S8.** In §6 say that the malnormality step uses `G=H*⟨τ⟩` (QUAD §11 Dyadic factor), so the §4 remark about needing
  only "closed dyadic image containing a conjugate of `c₀`" is not extended to this corollary. Give a reference for
  malnormality.
* **S9.** Replace "now possibly disconnected" by the one-line connectedness argument above, or leave it; and consider
  naming (6) and the abelian corollary in the §0 Result line, since they are the main new content of this pin.

### 7.6 Coverage at this pin
Independent re-derivation of every step of §6 and of the changed sentences. No machine computation is relevant to §6
(pure proof). Trusted inputs are as in §0, plus the classical malnormality theorem and local reciprocity for finite
extensions of `ℚ₂`. Still no ES or nonsquare-existence decision, no contradiction found or claimed, and no new
mathematics originated by the reviewer (the connectedness remark is a one-line observation about the author's algebra).
Later changes to FIBRES are not covered.

---

## 8. Addendum — final pin `8ff5c523bab9af8f3c5df5033d1fd472fb37ecbe` (audit 22:03–22:05 UTC)

**Verdict: ACCEPT (proof audit) rel. the same inputs. No MUST-fix, no new SHOULD.** This is the final reviewed pin and
supersedes §7 as the coverage endpoint. Ancestry `859cf02ea → 8ff5c523b` verified; the diff is four changed lines in
`notes/z110/FIBRES.md` only; `git diff --check` clean. All four changes were read in a word-level diff:

1. **§0 Result** gains "There is a cyclotomic constraint at every other odd prime, yielding the same conjugacy for abelian
   images if `q₂≠1` (§6)." Accurate summary of (6) and its corollary as audited in §7.2–7.3; no overstatement.
2. **§4** moves "Thus P has an m-th root modulo q" back next to the construction of the component. Reorder only; the
   cosmetic point from §7.1 is resolved.
3. **§6 malnormality (S8)**: now cites the Herfort–Ribes intersection theorem and states "here we do use `G=H*⟨τ⟩` of
   QUAD §11". Resolved; the dependency is now explicit.
4. **§6 divisors of `P^m+1` (S9)**: "possibly disconnected … componentwise" is replaced by connectedness from the dyadic
   fibre. Correct: each connected factor is finite étale of positive constant rank over the connected base, so it has a
   nonzero fibre over `ℚ₂`, and the total fibre `ℚ₂[T]/(T^N+1)=ℚ₂(ζ_{2N})` is a field, leaving one factor. The §5
   kernel/norm argument then applies verbatim. Resolved.

**Open item carried forward (not the author's to fix):** S6. I have not opened `REVIEW_QUAD{,2}.md`, so their coverage of
QUAD §§10–11 at `fb32767b7` is unverified by me; the orchestrator should confirm it before export.

**Cumulative status at `8ff5c523b`:** FIBRES §§0–6 audited across four pins (`d5ebfc9a0`, `58eb75d79`, `859cf02ea`,
`8ff5c523b`), each as a diff against the previous one after a full first read. S1–S5 and S7–S9 resolved; S6 as above.
No ES or nonsquare-existence decision, no contradiction found or claimed. Later changes to FIBRES are not covered.
