# REVIEW_NUMERATOR_OPUS — hostile cross-lab review of `notes/z108/NUMERATOR.md`

Reviewer: Claude Opus (z108, review role, not a lane). The first pass covers `4cec7763c` §§0–7. The R2 addendum covers final `01f5fb749`, which adds §§8–9 and a new Scope line; §§1–7 are byte-identical to `4cec7763c`.
Sources read: the note, `scripts/z108_numerator.py`, `scripts/z108_numerator_slots.py`, `data/z108/numerator/{check,slots}.txt`, `Z73_ES_ROW_DESCENT.md`, `notes/z108/ADD.md` §§1–5 at `f648c888b`, `BRAINSTORM/ident_numerators.md`, `reviews/novelty-audit-2026-10d.md` §5, `Z66_UCOVER.md` (Thm T statement) and `D/REVIEW_ADD_OPUS.live`.

**Overall verdict: ACCEPT as BARRIER-SCOPED, with two MUST items (priority citations and one model-precision sentence).** I checked every proof step by hand, re-derived the key identities, and ran independent finite replays. I found no mathematical error and no candidate ES proof. Nothing here claims ES, Sierpiński or Schinzel in ℕ, and the scope lines are accurate.

## 1. Verdicts by claim

| claim | verdict | notes |
|---|---|---|
| Lemma C, sufficiency (two base families; Type I/II multi-witness families, `ma ∣ α+e`, `ma ∣ αe+1`) | **CORRECT** | All identities re-derived. Integrality uses only CRT at the stated moduli. The T∤ad arguments are correct. |
| Lemma C, necessity: polynomialisation (rational function integral on an unbounded sequence ⇒ polynomial; gcd = polynomial × bounded factor via the resultant/Bézout constant; ET-style a,b,c,d,e) | **CORRECT** | The reduction `e/J` and `J=abd`, `a+b=ce` is checked in both types, as is `gcd(e,J)=1`. |
| Degree analysis (II: `deg(abd)=1`; I: `deg(acd)=1`, f constant unless b is constant; the irreducible `T²+mc²d` kills deg a = deg b = 1) | **CORRECT** | The identities `bf=Ta+c`, `ef=ma²d+1` and `(macd−T)(mbcd−T)=T²+mc²d` are verified. The case split into the 5 rows is exhaustive; I re-enumerated it. |
| Row reductions (3→1/4, 5→2/4, coprime normalisation of rows 1 and 4) | **CORRECT** | |
| Descents, rows 1/2/4 | **CORRECT** | Row 1: `b,c<L` and `b≡c mod L` force `b=c=1`, `A∈{1,2}`. Row 2: Vieta descent with the same `t`; `f'≡−1 mod m` keeps `f'>1`; 2-adic step `k=1`. Row 4: two-step Vieta descent, residues mod Q preserved, terminal `(Q,1)` gives `h=1`, `L=X−Y`. L=1 is excluded in every branch, as needed. |
| Profinite specialisation | **CORRECT** | `T≡α mod D` is the CRT class (−1 on the ℓ-part, +1 elsewhere). Dirichlet supplies primes `p→α` in Ẑ. The fixed-modulus divisibilities pass to α. Integrality on a whole class follows from the common coefficient denominator. |
| §4 profile choices (forward: ℓ≡3 mod 8, ≡1 mod the odd parts; converse: ℓ≡1 mod 4, ≡−1 mod the sources) | **CORRECT** | Checked the edge cases m_odd=3 (6, 12, 24: −2 is unreachable because m is even), the pure powers of 2 ≥ 8, and ℓ∤m. Consistent with Schinzel 2000 (1): for 4∣m and ℓ≡1 mod 4, α is a square class, so C fails. |
| Theorem A (models) | **CORRECT rel. Z73 §§1–3**, MUST-precision (M2) | In Z73 models, `E_m(P)` is exactly polynomial solubility at the profile: the §1 descent works for any constant c, including m/P. Compactness over the finite fragments is valid, and every quantity used is first-order. |
| Theorem B and the decision-procedure extension: witness quantifiers | **CORRECT** | Shown: ∀ menu ∃ reduced class `α mod M` (also `1 mod H`) ∀ large prime p there ∃ a valid input, namely the polynomial witnesses (K of each type), on which **every** menu output fails. This is stronger than "not at all large primes". Floors, gcds, comparisons and fixed-modulus tests stabilise on a refined class. The claim "prime-valued polynomial on a progression ⇒ constant or T" is checked, including Schur and Dirichlet on the root class. The stated exclusions (loops, primality branching, composite calls) are honest. |
| Theorem D, identity (1) and the prime lift | **CORRECT** | `d(w)=d` for Type I. `(−d/f)=1`, `f≡3 mod 4`, `f≡−p mod 4d`, and the even Kronecker character give `χ(d)=−1`; the divisor pairing s↔d/s follows. Independent replay at 7 primes (table §2). |
| §5 widths: Hu-conditional upper bound, Linnik lower bound | **CORRECT as labelled** | The Linnik example (a,b,c,e)=(1,22,1,23) is verified, the `χ(r)=(−23/r)` computation is checked, and the asymptotics are checked. The upper bound is correctly marked conditional on Hu 1.1. |
| Prop E (eventual prime ⇔ eventual all, effective) | **CORRECT** | The identity `b/N=1/x+…` is re-derived. The CRT classes for r are reduced. Replayed for 9 numerators × 6 primes. Probably folklore in substance, but the effective small-prime handling is stated correctly. |
| §7 finite data | **REPRODUCED** | The author's replay is byte-identical. Independent engine (reduced residual + full factorisation, no shared code): the zeros 8/11, 8/17, 8/131, 8/241, 12/1873 and 12/2593 hold with 4 and 5 working there, 8 works at 127, 137, 239 and 251, and 4201 and 26041 are prime with the stated residues. The ct4 four-prime control was **not** independently re-run; my run was too slow and is reported only through the author's engine. |

## 2. Independent replays (reviewer files in this directory)

`REVIEW_NUMERATOR_OPUS_xcheck.py` is my own engine, and every positive witness is `Fraction`-checked. Run it from this directory as `uv run --offline --no-project python REVIEW_NUMERATOR_OPUS_xcheck.py <parts>`.

* **Part 3 (Lemma C necessity, brute force).** For m=4..24, odd primes ℓ<60 with ℓ∤m, and all row parameters ≤10, there is **no** solution of rows 1–5 when (C) fails. There are 82 (m,ℓ) pairs with (C) true and some hit in the box; pairs with (C) true and no hit only have large ℓ^j, as expected for the box. This tests the descents, not the derivation of the rows.
* **Part 4 (Theorem D).** `Σ_{χ=+1} f_I(4s,p) = Σ_{χ=−1} f_I(4s,p) = ½Σ τ(d(w))` holds exactly at p=193, 409, 577, 1201, 2521, 3361 and 4201 (values 6, 18, 12, 10, 7, 17, 35), all of which also have Type II triples.
* **Part 5 (Prop E).** Passes.
* **Part 2 (sufficiency formulas over a large (m,ℓ) grid): INCONCLUSIVE.** The run was stopped after about 12 minutes because of a naive CRT loop, and it was not rerun on the user's instruction. The formulas were verified algebraically instead.
* `REVIEW_NUMERATOR_OPUS_slots_small.py` covers Thm F and is described in R2 below.

## 3. Priority and novelty

* **MUST (M1).** Lemma C needs a nearest-literature paragraph. The note says "no claim of external priority" but cites none of the following:
  * Schinzel, Funct. Approx. 28 (2000) 187–194: for 4∣m, no polynomial identity on quadratic-residue classes; also the case m>3b.
  * Schuh, hal-04368730 (2024): restrictions on polynomial solutions of `m/(a+bw)` for prime b (abstract only; the PDF has not been read in the campaign).
  * Mordell and ET Prop 1.9: the m=4 case of (C) is just ℓ≡3 mod 4, which is the classical Mordell-type family.

  Lemma C (an exact criterion for every m≥4 at a single-sign profile) is **apparently new** as far as local sources show, but the overlap with Schuh cannot be excluded unread; label it accordingly.
* **Side finding, not in any master file.** `BRAINSTORM/ident_numerators.md:18` quotes Schuh's Cor. 2 as "for (n₁,m)=1, n₁ prime, identities mod n₁ need n₁=m or n₁≡3 (4)". Lemma C, case `L=ℓ=m−1`, gives an explicit counterexample to that statement as quoted: `6/(5w+4) = 1/(w+1) + 1/(5w+4) + 1/((w+1)(5w+4))`, where n₁=5≡1 mod 4 and (5,6)=1. More generally there is an identity modulo every prime ℓ for numerator ℓ+1. Either the quote omits a hypothesis or Schuh's corollary is wrong. Suggest an erratum line in that BRAINSTORM file. This is non-blocking for NUMERATOR.
* Theorem D sharpens ct4's `larger_iff`, with T10 as its engine (`Z69_TWIST.md`). The Jacobi mechanism is the ET Prop 1.6 / Yamamoto one, so it is known in substance; the exact balance identity (1) is a neat repackaging. Theorem B is new to the campaign as a uniform-transformation obstruction; it is in the spirit of DISCOVERIES #2/#7 (Mordell–Schinzel), but those concern identities, not witness→witness maps.

## 4. MUST / SHOULD fixes, first pass

* **M1** (priority): see §3.
* **M2** (Theorem A precision). Model A has `P≡1` modulo **every** standard integer and `E_4(P)`. Yet the class of one is sterile for every m≥4 (`BRAINSTORM/ident_numerators.md` Lemma 3.1; TRANSFER 5.1(ii)): in a Z73 model with profile 1, `E_4(P)` fails. There is no contradiction. The compactness limit is **not** a Z73 profile model, the prime ℓ playing the role in §4 becomes **nonstandard**, and `E_4(P)` is witnessed through a nonstandard `ℓ^j≡−1 mod 4`. Add one sentence saying so; otherwise a reader will see an apparent clash with "1 is uncovered".
* S1: The §0 `Label` line should list the new dependencies (F elementary; G rel. ADD at `f648c888b`), and `Review:` should be updated once cross-review lands.
* S2: In Theorem B, make explicit that the bad inputs are the §2 polynomial witnesses evaluated at p, so they are uniform in p on the class.

---

## R2 addendum (final `01f5fb749`, reviewed 2026-12-15)

Delta `4cec7763c..01f5fb749`: a new Scope line, §8 (Theorem F) and §9 (Theorem G), `scripts/z108_numerator_slots.py` and `data/z108/numerator/slots.txt`. §§1–7 are unchanged, so my first-pass items M1, M2, S1 and S2 are still open; they were not yet communicated when R2 was written.

### Theorem F (two-slot exchange between 4/P and 5/Q at close primes): **CORRECT**

I checked every case by hand.
* **Setup.** `sA=mg−kf` and `sB=qg−pf` re-derived; `f∣q²` and `g∣p²` from `gcd(A,B)=1`; `uv∣B`, `u+v=AC`, `u≤2B/A`, `C≤(B+1)/A`.
* **g=1.** This forces `f=1`, `(m,k)=(5,4)` and `s=A=1`. The exception is realised by `(2B,2B,PB)` and `(2B,2B,QB)` with `B=Q−P`, which I checked directly. `P≡3 mod 4` is correct.
* **g=p.** `f=1`, `A=kT−1`, `v=pt`. The congruence `A∣mu+kt` is checked, and so are the three subcases. For `(m,k)=(5,4)` with `u=T`, the value `5T+4` lies strictly between A and 2A.
* **g=p², f=q.** `A=mpT−1`, `pq∣v`, `p∣u+C`, and `u+C≤(3B+1)/A≈3q/m<p` for both orientations.
* **g=p², f=q².** `s=1` and `T=(q−1)/4`. The congruences `C≡4u (q)` and `C≡−5u (p)` are re-derived, giving `p∣9u`.
* **g=p², f=1.**
  * Re-derived `A(Jh−1)=p(1+muJ)` symbolically: it reduces to `k(pq−1)=mp²+sp−k` and `J(mpC−h)=pq−1`.
  * `hC<s`, `st∣h²+shC−mkC²` and `|·|≤22s²<p` are all checked.
  * `r=h/C` is an integer root of `r²+sr=mk`, and the factorisation `k(pq−1)=(mp−r)(p+k/r)` holds.
  * `rp−k∣2sk` is impossible.
* **Size hypotheses** (`min≥10⁶`, `s≤√min/10`) suffice for every inequality used. In particular `s≤√p/10` holds in both orientations, because p is the prime of the larger fraction and `p≥min`.

Replays:
* The author's `slots` replay is byte-identical (69 s).
* My independent small-scale probe `REVIEW_NUMERATOR_OPUS_slots_small.py` uses my own engine and full pair intersection, and lies partly outside F's size hypothesis. Over all prime pairs with `3001≤P<9000` and `s=5P−4Q∈{±1,±3,±7}`, all 32 pairs with s=−1 share two slots, and **none** of the 246 other pairs do.

Scope is honest: prime inputs, the specific (4,5) pair, two shared slots, and no composites. Triage METHOD-CX / BARRIER-SCOPED (one FRONTIER §6 line at most). Novelty: elementary and apparently new; it is minor because it excludes one natural cheap mechanism.

### Theorem G (global eventual premises toward ES in base B): **CORRECT relative to ADD Thm A at `f648c888b`**

* **Positive direction.** Scale denominators by `m/4` inside B.
* **Biconditional side.** Ordinary counterexamples are bounded; the search bound `x≤3n/m, y≤2nx, z≤nxy` is valid for general m.
* **Negative direction: the model checks.** I checked each modification against ADD §§3–5.
  * The witness: `Q≡−u (d)` and `d≡−1 (Mu)` give `Q=MuCv−u−v` and `(uvC,QvC,QuC)` for `M/Q`. This is re-derived, and v is integral at every column because d is a unit off d.
  * Square marks: `d≡1 mod 4` and `d≡−1 mod M` are compatible **exactly** because `4∤M`. `P≡−1 mod d` is a square unit at d, so ADD's square pullback (the reason for `¬E_4(P)`) is undisturbed, and the extra settled column is independent of the protected congruences. Correctly flagged under F1: this is where 4∣M must fail, consistent with Schinzel (1).
  * Tuples and horizontal primes: the `4u→Mu` swap and `3 mod 4→−1 mod M` swap are harmless. Chebotarev disjointness from `ℚ(ζ_d)` uses only unramifiedness at d, and every nontrivial subfield of `ℚ(ζ_d)` ramifies at d. Bit-zero marks stay square at d by the ordinary-choice rule.
  * Coverage: every infinite prime of R is a mark, a tuple output or a normalised horizontal prime, so every infinite prime has `E_M`. ADD's external finite factorisation gives every infinite n an infinite prime factor, which yields `Ev_m` for all `m∣M` with an infinite threshold.
  * Marks are cofinal in every interval of infinite length, so `¬Ev_4` holds.
  * Forbidden-sum (Goldbach) constraints become vacuous (`S=∅` in the types).
* **Corollaries.** `B+full Sierpiński ⊢ Ev_4 (or ES) iff Sierpiński is false in ℕ` is correct; for the true side, standard inputs keep their standard witnesses. The compactness extension to all standard non-multiples of 4 is valid, since `Ev_4` is a first-order sentence.
* **Dependency status.** G inherits ADD Thm A. The only review there is `D/REVIEW_ADD_OPUS.live`, which is **preliminary** but finds "Thm A correct, all forbidden-sum cases closed". ADD's tower construction is long and sketch-level in places. G's "PROVED relative to ADD §§2–5 at `f648c888b`" is therefore the right label; G must be downgraded if ADD Thm A is.
* **What G does not say.** It separates only *toward* ES in a weak base. The note says so, and also says that §2's α cannot be an ADD mark (P−1 would have infinitely many ordinary prime factors, so finite factorisation would fail). That observation is correct.
* Novelty: an adaptation of ADD's machinery, new to the campaign, with no external literature on weak-arithmetic separations of Schinzel numerators found or expected.

### R2 MUST/SHOULD

* **M1 and M2 from the first pass still apply**; they are unchanged in `01f5fb749`.
* **M3 (§0).** The `Label:` line must name F (elementary) and G (rel. ADD Thm A, review preliminary) separately. `Review:` must cite this report.
* S3: In G, say once that "infinite threshold" witnesses `Ev_m`, so that no standard threshold is claimed. The model's `Ev_m` holds only with a nonstandard N unless the standard instances are true in ℕ, as in the Sierpiński corollary.
* S4: The §8 opening example (`5P−4Q=+1`) is the *non*-exceptional sign. Add "(this sign is excluded by F)" so the reader does not take the illustration for the exception.

**Final verdict on `01f5fb749`:** Theorems C, A, B, D, E and F are CORRECT; Theorem G is CORRECT relative to ADD Thm A. The note is BARRIER-SCOPED with STATUS delta none, which I endorse; at most one FRONTIER §6 line merging B, F and G. Fix M1–M3 before export. No CLAIMED ES result.
