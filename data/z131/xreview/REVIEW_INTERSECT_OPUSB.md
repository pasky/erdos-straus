# Hostile review B (Opus) of z131 INTERSECT at `23d29bcd8`

Reviewer: Claude Opus 5.5 (side agent z131-rintersectb), cross-lab review of an Astra-authored note.
Object: `notes/z131/INTERSECT.md` at `23d29bcd8`, i.e. the whole note. That commit changes nothing else (no scripts, no data).
Primary sources: Hughes arXiv:2612.15815v1 (local `h.txt`, §§4–9, pp. 23–36 of the text), WIDE `643c46606` §§2, 7.
I also looked at the later commit `92b2e8b0c` ("include forced zero products in exceptional determinant classes"),
but only to check that it fixes finding F1.

**Verdict: ACCEPT-WITH-FIXES.** The architecture holds: centred edge factor, multiplication operator on new SL₂ registers, degree truncation, asymmetric Schur test, and transfer by expanding into residue classes. I found one genuine
error of substance, F1: the one-point local probabilities in §3 are false as written. It does not break the proof. It was found independently
by REGISTER and is fixed correctly in `92b2e8b0c`. I found no fatal gap in §4.1 or §4.2. The remaining fixes concern form and precision.
**Triage:** I agree with NULL for STATUS, i.e. an input lemma, with STATUS delta none. **No CLAIMED proof of ES is involved.**

## 1. What was checked, and how

| item | method | outcome |
|---|---|---|
| (3): arguments `t=mk`, `t′=m′k′` and the relation `b(t+ν)=a(t′+ν)` | by hand against Hughes (8.3), which has P=(Dbm,s), Q=(Dar,k); exhaustive check over SL₂(F_r), r=7,11,13, random edges | correct; no violation of the relation |
| §3 one-point law of t | exact count by hand, then exhaustive enumeration | **wrong as written (F1)**; the 12/r hit bound survives |
| (4): mean, total-variation (TV) argument | by hand | survives with ≤15 exceptional classes instead of 9 (F1) |
| (5): fixed-field count; nontriviality of each affine congruence | by hand, all four cases; enumeration of (h, a−b) mod r for r=7,11,13 (random 5% sample of (Q,W,D,a,C)) | correct; never more than r of the r² pairs |
| §4.1: frame lift, Schur weights, parts α/β/γ, loop operator for the truncation error | by hand, line by line | correct (details in §3 below) |
| §4.2: tail bound (8), telescoping, absolute word | by hand, including the numerics of (8) | correct; one direction of the telescoping must be stated (F4) |
| §5 transfer: class expansion, modulus and count logs, majorant | by hand against Hughes (8.8)–(8.9) and Lemma 35 (error `AB S² min(A,B)^{−1/100}`) | correct |
| §2 parameter bullets against WIDE §§2.1–2.2, 7 | by hand, every inequality | correct asymptotically; the onset is astronomical (F7) |
| example in §1 (`mk=u(4bs−1)`) | by hand | correct: three marks, `C(C+ν)≠0` after the stated exclusions, marks distinct |

Not checked: WIDE §§2–3 and §7 themselves. They are reviewed elsewhere (WIDE reviews at `2e93b544e` and at `643c46606` §§7–9), and I took them as inputs.
Also not checked: Hughes's own Lemmas 26, 27, 32 and 35, beyond what INTERSECT re-uses; CORREL; and the major-arc tail details of WIDE §2.3 at the new
parameters, beyond the log-loss bookkeeping in the third bullet of §2. I did no large computation: one script, under 90 s and under 1 GB, run in a
`mktemp -d` scratch directory (`/tmp/tmp.HVr8IzK8RB/chk.py`, not committed).

## 2. Findings

### F1 (substance, non-fatal; fixed downstream). The §3 one-point probabilities are false.
The note at `23d29bcd8` says: "at any specified nonzero value the probability for t is `r/(r²−1)` … Both are `1/r+O(1/r²)`".
Exact count when det≢0: (P,Q) is uniform on the r(r²−1) matrices with that determinant δ. Since P₁Q₂ − P₂Q₁ = δ, the
event `t=C` with C≠0 gives `P₂Q₁ = D[b(C+ν)−aν]`. This leaves (r−1)² matrices generically, but **(r−1)(2r−1)** matrices when the right side
vanishes, i.e. when `t′=0`. So P(t=C) = (r−1)/(r(r+1)) generically, but (2r−1)/(r(r+1)) ≈ 2/r on the class
`b(C+ν) ≡ aν`. My enumeration's worst case was r·P = 25/14 at r=13, exactly on that class.
* **Consequence.** The claim "TV error O(1/r²) unless a simultaneous hit is possible" is false. There are three further classes per argument, so 6 in all, where
  TV_r is of order 1/r.
* **Repair.** Count the exceptional classes as `b(C+ν)=a(C′+ν)` with C, C′ ∈ marks ∪ {0} and at least one of them a mark. That gives ≤15 classes, and C+ν≠0
  keeps each one a single class. (4) then holds with the same proof, with weight `≪2^K(1/r+1/Y)·(1/r)` per prime. The hit bound 12/r survives: each single-mark
  probability is <2/r, and there are 6 events.
* **Case r | a−b.** Q=λP, so t = λP₁P₂/(Db), and P(t=C) = 1/(r+1). The note's value is right here, even though the derivation is not given.
  Also t′ = t in this case, so this is the class C=C′ of the exceptional list.
* **Status.** `92b2e8b0c` states exactly this repair (crediting REGISTER), and I checked its text.

### F2 (precision). Notation collisions in the analytic core.
Several symbols mean two things:
* `B` is Hughes's old cutoff KR and also the new degree cutoff 10⁸Rw.
* `I` is Hughes's sector index (S, I) and also, in §4.1, J₁∩(active set).
* `J` is Hughes's list size and also the `J₁` of (5) and §4.1.
* `b` is a band product in the proof and also the arrival in §1. This one is flagged.
* `Ht` is used undefined. It means the number of hit primes on the edge.

Rename the new degree cutoff (e.g. `B♯`) and the intersection set (e.g. `I♯`), and define Ht.

### F3 (form). A dead bound in §4.2.
The sentence "if one only uses a factor 2 for the tail … ≤ 4(9/2)^B exp(336Rw)" gives a bound that grows, and it is not used. Delete it.
Keep only the 1000^{−B} version, which I checked: (9/1000)^B · exp(1.92·10⁵Rw) = exp(−(4.7·10⁸ − 1.9·10⁵)Rw) ≤ L^{−10⁷R}.

### F4 (precision). The telescoping direction and the meaning of ‖A‖=O(1).
The telescoping must be written as A_n⋯A_1u − P_n⋯P_1u = Σ_k P_n⋯P_{k+1}(1−Π)A_k⋯A_1u, with P=ΠA.
* **Why this direction.** It uses only the §4.2 tail bound on *unprojected* words. The other ordering would need (1−Π) applied to projected words, which §4.2 does not give.
* **What ‖A‖=O(1) means.** It is meant on vectors of old degree ≤KR, which is all that a word of length ≤R from the vacuum ever reaches. The phrase "holds also for the absolute raw kernel … before old register
  isometry, in line variables" could be read as a bound on ess sup_ω ‖|A|_ω‖, i.e. the *uncompressed* norm. That is neither claimed in Hughes nor needed here.
  Say: "on the range of the old compression; via Lemma 25 the absolute word from the start vector has norm ≤ O(1)^k".

### F5 (precision). Make the Efron–Stein degree statement explicit.
In §4.1 and §4.2, state that f_{J₁} depends only on g_r, r∈J₁. Hence its Efron–Stein degree is ≤|J₁|, so (1−Π)(truncated polynomial)=0.
Also state that |f_{J₁}| ≤ 2^{|J₁|} because erasing an observation means setting it to the blank outcome, which is a legal input of F.
* **Check of (6).** The error equals |f| + Σ_{j<T₁} binom(Ht,j)2^j ≤ 1 + 3^{T₁}binom(Ht,T₁) when Ht ≥ T₁. I checked this, and the sharper constant 1+2^{T₁} also holds.

### F6 (form). Constants in §4.1 are stated without derivation.
* The bounds `L^96`, `(96w)^{T₁}/T₁!` and the 48/r = 2·2·12/r split (subset coefficient × the two output choices × hit) should be derived in one line each.
* For the mean of order T₁, the bound (24w)^{T₁}/T₁! already suffices. That is harmless, but as written the reader cannot tell which factor 2 is which.

### F7 (scope). The onset is astronomical, not merely ineffective.
* **Where it bites.** K log(J+1) ∼ w^{1.1} must beat log U^{1100} = 3.3·10⁵w (dirty sectors ≪ U^{−1100}). This needs w^{0.1} ≳ 3·10⁵, i.e. log log p ≳ 10^{55}.
  The x^{−1/(3000w²)}-versus-U^{−1900R} step and T₁ log B = o(log Y) are also very late.
* **Scope.** "No effective onset" is accurate. Any downstream "all large p" use inherits a non-computable-in-practice threshold, and the label should say so.

### F8 (form). Leftover review status and wording.
* "Review: none" is stale; list this review and REGISTER.
* In §1, the sentence "This variant does not need the marked primes below the band primes" is ambiguous. Primes in [L^{10⁹}, f) are below the bands and *are* allowed in 𝓛.
  Say which application does not need them.
* Note explicitly that 𝓛 excludes primes < L^{10⁹} and primes in the K bands. So "small-prime mask" means primes in [L^{10⁹}, exp(L/e^{w^.98})] minus the bands. In particular it does not
  cover the smallest primes. This matters for the intended 3-strict-move use.

## 3. The focus items, line by line

**Reduction (§2).**
* **Masked minus μ² times unmasked.** The masked Cauchy square minus μ² times the unmasked square has exactly the raw kernel times H = F(t)F(t′)−μ². The term (a,b)>1 is removed
  absolutely, as on Hughes p. 30, and t≠0 holds since a≠b.
* **No comparison term.** Dropping the comparison term is legitimate. The unmasked square is bounded by WIDE, including its major arcs. In the difference, the clean sector is made small by
  the centring of H, not by Fourier analysis, and the dirty raw bounds of Lemma 27 are absolute.
* **Hughes's inequalities still apply.** (8.7), (8.10)–(8.12) apply unchanged since |H|≤1. The exponent bookkeeping L^{−7000R} → L^{−3400} → xY L^{−1000} → (1) ≪ xL^{−200} checks
  out, with O(L) dyads.
* **Symmetry of H.** H is symmetric under the adjoint: for the edge (t,s), P↔Q and a↔b swap t and t′.

**Tensor/sector treatment (§4 head).**
* **Model.** The model is ∫⊕ over the new variables g of Hughes's operator, with the edge blocks multiplied by H_{s,t}(g). Lemma 25 extends verbatim, tensored with the
  identity on the new factor.
* **Dirty sectors.** In the line-basis lift, each entry of (5.5) becomes a block Π M_H Π of norm ≤|raw entry|. The block-Schur inequality ‖[B_st]‖ ≤ ‖[‖B_st‖]‖ then gives
  Hughes's raw bounds. At these parameters ε^{1/2} ≈ exp(−w^{1.1}/2), and 4^K·2^K·ε^{1/2} ≪ any power of L.
* **Clean sector.** The absolute raw clean Schur sum is ≤16 Σ_b m(b) ≤ 16.

**Activated-register Schur (§4.1).**
* **Frame lift.** I checked the lift against the identity M_h = Σ_g h(g)⊗_r|g_r⟩⟨g_r|. The cases are:
  * QQ needs equal labels, entry h(g).
  * QP and PQ carry the factor |G_r|^{−1/2}.
  * PP is the average.
  * Coordinates outside J₁ carry the identity on labels, since ι1ι* = Q.

  With the weights |G_r|^{−1/2} per active coordinate, the net weights are exactly as the note says: 1 for keep or release at a fixed active input, and the uniform probability for create or average.
  Hit events at different primes are independent for a fixed edge.
* **Asymmetric Schur test.** This is the key mechanism, and it is sound.
  * The forward sum over created coordinates costs Σ_r 48/r ≈ 48w (L^{96}), which is not small.
  * The sum from a fixed end ranges only over the ≤B active coordinates there. By (5), each costs 1/r ≤ L^{−10⁹}, so binom(B,i)24^i L^{−10⁹i} is tiny.
  * Parts α (J₁ meets the active input) and β (J₁ meets the active output only) each have one small direction and one O(L^{96}) direction, so the geometric mean is small.
  * Part γ (neither end active on J₁) forces equal active sets. Its entries are *exactly* E h_{J₁}. This is the "exact cancellation": PP-compression of a multiplication operator is its mean.
  * Re-adding the J₁ that meet E costs ≤24B L^{−10⁹}L^{48}. Summing gives E H^{trunc}, which is E H up to (24w·3e/T₁)^{T₁}. Then (4) applies.
* **Check of (5).** I verified the four nontriviality cases:
  * t: Q₂=0 means no hit; if Q₁≠0, the h-coefficient Q₁Q₂≠0; if Q₁=0, the constant −CDa≠0.
  * t′: Q₁=0 means no hit; if Q₂=0, the coefficient Q₁DW₂≠0 since det(Q,W)=−ν.
  * The (6.1) box and the count (1+A′/d)(1+B′/e)·2^K/Y ≪ 2^K(Y^{−.1}+1/∏r) are right.
* **Truncation error.** It is handled by Cauchy–Schwarz with the positive loop multiplier Λ_s(g) = Σ_t|A(s,t)|λ_{st}Z_{st}(g). Note that ∫|x_s|²Λ_s = ⟨x_s, M_Λ x_s⟩ with x itself in ran Π, not |x|, so the compression applies.
  Λ splits into T₁-set indicators, and the same α/β/γ analysis applies, with the factor (1+3^{T₁}) on both sides.

**Degree budget (§4.2) and transfer (§5).**
* **Degree budget.**
  * The expected number of hit primes per step is ≈6w, against B=10⁸Rw.
  * Per path, P(nonzero observation at r) ≤ 12j/r, so E 4000^N ≤ exp(4000·48Rw) and (8) holds.
  * The triangle inequality over paths at a fixed state and fixed ω uses nonnegative path weights and the nonnegative start u_ω.
* **Transfer.**
  * Positions at the root are exactly gEz_j (Lemma 31). So H on an arithmetic edge is a function of g mod r together with the path data, and the trace includes all positions in W, independently of the
    support of β.
  * The class expansion over |J|<B costs, in logs, O(B log max𝓛) = 10⁸w·e^{w^{.86}−w^{.98}}L = o(L/w²), both for the number of J's and for S_J. Against Lemma 35's error `ABS²x^{−1/(200w²)}`
    this is negligible.
  * The majorant (1+3^B)Σ_{|S|=B}1[S⊆hits] is a sum over B-sets, so it transfers too. Its model mean is ≤L^{−5·10⁶R} per path, against the absolute model trace ≤O(1)^{2R}.

**Sharpest claims, stress-tested.**
* (i) Could a single edge's H have large degree? Yes, ~6w on average. That is why the per-step bound needs the Schur asymmetry, not a degree bound. It does not rely on one.
* (ii) Are the band lines and the new variables jointly equidistributed? Yes, by CRT. 𝓛 is disjoint from the bands and from ν.
* (iii) Does β's prime support (P₂=k′≢0 mod r) bias the model? No, as just argued: the trace is over all positions.
* (iv) The marks exclude C≡0 and C≡−ν. Only C≠0 is used (in (5)); C+ν≠0 is used only to keep each exceptional relation a single class.

## 4. Required fixes, by location
1. §3: replace the one-point law and the TV classes as in `92b2e8b0c`. That is done downstream, and I confirm the replacement is correct (F1).
2. §4 head: say precisely in what sense ‖A‖=O(1) holds (compressed, or along words from the vacuum), and drop the "line variables" phrasing (F4).
3. §4.2: delete the factor-2 tail bound, and state the telescoping identity explicitly in the direction that uses unprojected words (F3, F4).
4. §4.1 and §4.2: state the Efron–Stein degree fact and the erasure-to-blank convention (F5). Derive the constants L^{96}, 48/r and (96w)^{T₁}/T₁! (F6).
5. Throughout: disambiguate B, I, J, b and define Ht (F2).
6. §0 and §1: Review field (list this review and REGISTER); the onset caveat (F7); the precise prime range of 𝓛 and the ambiguous sentence in the example (F8).

None of these changes the statement (1), the label PROVED (relative to the cited inputs), or the triage.
