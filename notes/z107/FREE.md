# z107 FREE — independent Claude direct attack on ES at all hard primes (fourth origination slot)

```
Result: no proof, no disproof. Five fresh mechanisms screened; the pressed one (mod-p small-value forcing, a
        two-squares/Thue analogue) fails at its first step: square-root lattices mod p exist only on the χ_p = +1 side,
        where no Type I level lives, and the Type II order is ramified at p (§4). No new lemma survives as new.
Label: Assessment (screen §2, §4.3) + PROVED (elementary: L2′ §4.1, §4.2 dichotomy); L1 is prior (§0.1 item 3)
Scope: ordinary ES at primes p ≡ 1 (mod 4), mainly p ∈ 𝔐; nothing proved or disproved about ES; §3 data are for the
       restricted families stated, p ≤ 40 000 only, single engine
Review: Astra hostile review of checkpoint 1 (d13efb7a3), `data/z107/xreview/REVIEW_FREE_ASTRA.md` at 0f3f254ad:
        REJECT as written / NULL retained; all its corrections applied below (§0.1). This revision is unreviewed.
Triage: NULL (mechanism) + METHOD-CX (same root cause as z84 GEOM_LATTICE Cor 3.1; merge there if recorded at all)
STATUS delta: none
```

**ES is OPEN.** Nothing here is CLAIMED.

### 0.1 Corrections applied (Astra review at 0f3f254ad + orchestrator items); witnesses re-checked by exact fractions
1. **§1 "Type I" was a slice, not a normal form.** For an ordinary Type I solution write x = jm, y = jw, (m,w) = 1, third
   denominator pZ. Then r := 4jmw − p(m+w) > 0, rZ = jmw, (r, mw) = 1, p ∤ r, so r | j, d := j/r and
   (x, y, pZ) = (rdm, rdw, pdmw), d = gcd(x, y, pZ). Checkpoint 1 silently imposed **r = 1** (= z84 GEOM_LATTICE Thm 1 (I)
   at its d = 1, i.e. (I.d) at j = 1). The general product is (4jm − p)(4jw − p) = p² + 4r²d with modulus 4rd.
   Witness (re-checked): p = 1009, (253, 86020, 7890380) is Type I with (m,w,r,d) = (1,340,11,23); j = 253 is squarefree
   and a **residue** mod 1009 (both 11 and 23 are non-residues). So the L1 sign statement is false for "j = gcd(x,y)" in
   general; it is correct for d = gcd of all three (character (−4d/·), 4d | 4rd).
2. **Inverse (divisor ⇒ solution) needs p ∤ c, c = 4j, imposed first.** Then D ≡ −p (mod c) is a unit and the cofactor is
   also ≡ −p. Without the guard: p = 4201, c = 12p, D = c − p = 46211 divides p² + c with cofactor 383 ∉ −p + cℤ
   (re-checked). This refutes the unguarded fixed-c inverse only. The variant "D | pm + 1, D ≡ −p (mod 4m)" is sound on
   the slice (j = (D+p)/(4m), w = (pm+1)/D).
3. **L1 is prior** (as a statement on the slice / with d = full gcd): z84 GEOM_LATTICE Thm 3(b); `POINTWISE_SPECTRAL.md`
   Lemma 2.4; `SYNTHESIS_SPARKS8.md` Lemma 4.1; `GEOMETRY_ES.md` Prop. 5.1 (folklore/BL); the proof of CT in
   `POINTWISE_SIZE.md` §2 already uses (c/p) = −1. On the slice the equation itself gives (p, j) = 1 also for composite
   odd inputs, and the odd-square case is T1 for this slice (z84 Thm 3(c) for the strict criteria), not a statement
   about ES at squares. Withdrawn as a lemma of this note.
4. **L2 was false** ({k = 0, b + c = 0} is a second line). Corrected as L2′ (§4.1), with the scope Astra gives: it rescues
   only the direct-line screen, not a no-lattice theorem.
5. **Type II.** The divisor/product form "kp + 1 has a divisor ≡ −1 (mod k)" is (★) only (FRONTIER §2.1), not full
   Type II, and not equivalent to the Type I slice: p = 5569 has (★) empty but Type II (1394, 205p, 6970p) and a slice
   Type I solution (j,m,w) = (17, 82, 65237) (re-checked). With least positive inverses, the F_p-inverse form (row B)
   captures exactly the (★) triples with b, c ≥ 2 (`Z60_DYNAMICS.md` Lemmas 1, 1′); b = 1 gives kc − 1 = p + c. At
   p = 92401 the only (★) triples up to swap are (48, 1, 1966), (984, 1, 94), and the inverse scan finds none.
6. **Genus is not sufficient; "no algebraic obstruction" withdrawn.** L1 clears one specified character, not the
   real-character shadow of the actual divisors: at p = 1009, j = t = 34 has (34/p) = −1 but p² + 136 = 1018217 is prime
   (re-checked), so both divisors are ≡ 1 (mod 4) while −p ≡ 3 (mod 4). And BM nonemptiness on the ambient variety does
   not exclude algebraic obstructions on slices. Row E now says only: none ruling out a prime was found.
7. **Screen A details:** with (k, b) fixed the real window has length 2p/(kb − 1) < p and the congruence fixes a coset of
   pℤ when p ∤ kb − 1 (else impossible in the box, b < p); count parameter cells, not "distinct lattices". The
   `GAUSSIAN_PELL_MENU.md` theorem covers specified finite polynomial inputs, not arbitrary conversions from
   pt = x² + jy²; that dichotomy is heuristic. The listed square roots (√−1, √±2, √±3, √5, √−7) hold on 𝔐, not on all
   p ≡ 1 (24).
8. **Screen D:** the set {kbc − b − c = p, k,b,c ≥ 1} is finite ((b−1)(c−1) ≤ p+1 for b, c ≥ 2; boundary by
   divisibility); the swap fixes b = c = u with u(ku − 2) = p, only u = 1, k = p + 2 at primes (and also at odd prime
   squares q², testing u ∈ {1, q, q²}). The fixed point has k ≡ 3 (4), so the 4 ∤ k part is **always odd** and the
   4 | k part always even — parity carries no information.

## 1. Fixed-input setup (classical; general dictionary = z84 GEOM_LATTICE Thm 1)

Fix a prime p ≡ 1 (mod 4).
* **Type I slice r = 1:** for c = 4j with **p ∤ j**: 4/p = 1/(jm) + 1/(jw) + 1/(jpmw), (m,w) = 1 ⟺ 4jmw = p(m+w) + 1
  ⟺ (cm − p)(cw − p) = p² + c ⟺ p² + c has a divisor D ≡ −p (mod c). General Type I: z84 (I.b): ∃ e, b and m | 4eb² + 1
  with m ≡ −p (mod 4eb), m + p ≥ 4eb.
* **Type II:** z84 (II.d): ∃ e, f and A | 4ef²p + 1 with A ≡ −1 (mod 4ef); (★) is the c = 1 line.
* **Shell form (z84):** ES(p) ⟺ ∃ e,b,d ≥ 1, m := 4ebd − p > 0, with m | b + d (Type II) or m | 4eb² + 1 (Type I).
  When gcd(m, d) = 1 the second alternative reads m | d + pb (4eb ≡ p/d mod m). Restatement, not new.

The **tie at fixed input**: one integer (p² + c, 4ef²p + 1, 4eb² + 1, b + d) must have a divisor in a class whose modulus
(c, 4ef, 4eb, 4ebd − p) is built from the same variables — B2.

## 2. Screen (Assessment unless labelled)

| # | mechanism | where it lands | failing step |
|---|---|---|---|
| A | mod-p small-value forcing (two-squares/Thue analogue) | pressed in §4 | §4.3 |
| B | F_p inverse map d ↦ d̄, k = (dd̄ − 1)/p | (★) with b, c ≥ 2 only (§0.1 item 5); FRONTIER §2.1 SL₂ form; z106 territory | not pursued (overlap) |
| C | Machin/Størmer: on the slice (p + √−c)(1 + m√−c) = −D + (pm+1)√−c = D(−1 + w√−c), arguments sum to π | for p ∤ c: ideal (D, p + √−c) with quotient ℤ/D (z84 Thm 2; Type II analogues `Z60_RAYCLASS.md` L1, `COMPOSITION_ES.md` 5.1); least-nonresidue anchoring is z84's I_q | B2 in ideal clothing |
| D | Zagier/parity on {kbc − b − c = p} | unique swap fixed point (1, 1, p+2) has k ≡ 3 (4) | parity of the 4 ∣ k part is always even (§0.1 item 8); P0 of `Z62_PARITY.md` |
| E | disproof mechanism | genus layer = z84 Thm 3 (one specified character); slices can carry further real-character obstructions (§0.1 item 6) | no obstruction ruling out a prime found |

## 3. Data (restricted families; exact finite runs, single engine, no cross-check)
* Slice r = 1 on the 108 primes of 𝔐 up to 40 000: empty only at **2521**; the least-nonresidue field t = q occurs (as
  squarefree part of the slice level j) at 73/108 and is that of the least level at 63/108
  (`data/z107/free/anchor_40000.txt`). At 409 the slice misses level 7 = q, but general Type I (z84 (I.b)) has level 7;
  at 2521 general (I.b) has level 11 = q (`scripts/z107_free_levels.py`, search eb ≤ p). Anchoring at I_q is z84's
  II₁ ∪ I_q (zero only at 3361 up to 10¹¹, STATUS §1F) — not pursued.

## 4. The pressed mechanism: small-value forcing from a mod-p lattice

### 4.0 Idea and the tie it was meant to force
Two-squares template: (i) a congruence holding on a **lattice** Λ ⊂ ℤ² of covolume p, (ii) Minkowski/Thue gives a nonzero
v ∈ Λ in a convex body of area > 4p, (iii) the value window (0, 2p) contains only the multiple p, forcing equality.
For ES the window step (iii) is real: kbc − b − c ≡ 0 (mod p) with 0 < kbc − b − c < 2p forces kbc − b − c = p (Type II
(★)); likewise 4ebt − 1 ≡ 0 (mod p) in z84 (I). The intended tie to force: one lattice vector whose coordinates are the
certificate variables, with the level and modulus read off from it. The missing implication: (i).

### 4.1 L2′ (PROVED, as polynomial containment over any field)
The affine lines contained in {kbc − b − c = 0} ⊂ 𝔸³ are exactly {b = c = 0} and {k = 0, b + c = 0}.
*Proof.* Parametrise a line by linear polynomials k(t), b(t), c(t), not all constant. If none vanishes identically,
deg(kbc) = deg(b + c) ≤ 1 forces at most one coordinate to vary. k alone: kbc − b − c = 0 for all t forces bc = 0, so
b + c = 0 with bc = 0, i.e. b = c = 0, a zero coordinate. b alone: (kc − 1)b = c with b varying forces kc = 1 and c = 0,
impossible; likewise c alone. If a coordinate vanishes identically: b ≡ 0 forces c ≡ 0 (the k-axis); c ≡ 0 likewise;
k ≡ 0 gives b + c ≡ 0. ∎ (Checkpoint 1's coefficient computation omitted the k₀ = 0 branch.)
Neither line mod p lifts into the box {4 | k, b, c ≥ 1, 0 < kbc − b − c < 2p}: p | k gives k ≥ 4p, p | b, c gives b, c ≥ p
(Astra). This only removes the direct-line version; it is not a no-lattice theorem.

### 4.2 Square-root lattices point to the wrong side (PROVED, elementary)
The two-squares-type lattices Λ_t = {(x, y) : x ≡ λy (mod p)}, λ² ≡ −t, give x² + ty² ≡ 0 (mod p) and, by Minkowski,
rp = x² + ty² with 1 ≤ r ≤ (4/π)√t. They exist **iff (−t/p) = 1, i.e. (t/p) = +1** (p ≡ 1 (4)).
* **Type I.** Every Type I level e has (e/p) = −1 (z84 Thm 3(b); for the full-gcd d in the general product, §0.1 item 1).
  So no Type I level has a lattice Λ_e, and every t with a lattice Λ_t is an empty level, with all of t·□ (z84
  Cor 3.1(i): p = u² + Dv² forces (D/p) = +1). Lattice-bearing fields and certificate-bearing fields are disjoint.
* **Type II.** The relevant order is ℤ[√−ep] (z84 Thm 2: ideal (A, 1 + 2f√−ep)); p ramifies, λ ≡ 0, and the mod-p
  lattice is {x ≡ 0 (mod p)}, carrying no information on A ≡ −1 (mod 4ef).
* **Run** (`scripts/z107_free_thue.py 40000`): at all 108 primes of 𝔐 ≤ 40 000, √−q mod p does not exist (q the least
  prime non-residue), so the "Thue lattice for I_q" pivot is refuted by construction; recorded in
  `data/z107/free/thue_40000.txt`.
* **T1.** At N² every Λ_t exists and no strict certificate exists (z84 Thm 3(c)); the mechanism never produces a
  certificate, so it proves nothing false.

### 4.3 Where it ends (Assessment)
A mod-p small-value argument needs a lattice on which the *certificate* congruence holds. L2′ removes the direct lines
of the (★) variety; §4.2 removes the square-root lattices for Type I (wrong character) and Type II (ramified). Other
lattices are not excluded by a theorem here. What is left is a congruence modulo the **moving** modulus (4eb, 4ef,
4ebd − p): the B2 tie, with no single lattice of covolume ≍ p to which Minkowski applies. Unioning over parameter cells
(k, b): windows of length 2p/(kb − 1), total ≍ p log²p, and an incomplete-Kloosterman count of the residues has main
term ≍ log² and error ≫ √p (B3). Same root cause as z84 Cor 3.1 (certificates live on the χ_p = −1 side, Lemma CT).

## 5. Falsifier table F1–F4

| screen | behaviour | label |
|---|---|---|
| F1 odd squares | all Λ_t exist at N², strict certificates never (z84 Thm 3(c)); no certificate produced, so no false statement; slice run empty at 9, 25, 49, 121, 225 | PROVED (cited) / run |
| F2 numerator 8 | §4.1–4.2 are numerator-blind (same character with e → 2e for 8/p); no positivity claimed, so 131/241 are not contradicted; 131 ≡ 3 (4) lies outside Thm 3(b) and indeed shows levels with (t/p) = +1 | Assessment / run |
| F3 composites | slice empty at 105, nonempty at 4545 (levels 22, 26, 37); no prime/composite separation claimed | run |
| F4 known zeros | 409, 577, 5569, 9601, 3361 ((★) zeros), 2521 (b = 1 line), 21841, 76441: slice empty only at 2521; general Type I has level q at 409 and 2521 | run |

## 6. Bottom line and the one resumable question
No mechanism; NULL. The structural point (not new in substance, z84 Cor 3.1): small-value forcing needs a lattice; mod-p
square-root lattices live on χ_p = +1, certificates on χ_p = −1. A resumable idea would need a lattice **modulo the
certificate modulus chosen before p is used** (e.g. in (b, d) modulo 4ebd − p); none is known.

### 6.1 Last lever checked (Assessment; restatement of z84 (I.b)+(II.b), not new)
At a shell point with **prime** m = 4ebd − p, 4ebd ≡ p (mod m) turns the two alternatives into m | 4eb² + 1 (Type I) or
m | 4eb² + p (Type II, since 4eb² + p ≡ 4eb(b + d) mod m). So ES(p) ⟸ for some (e, b), one of the two integers
4eb² + 1 (p-independent) or 4eb² + p has a divisor in the class −p, resp. −1 (mod 4eb). The Type I integer is the
p-independent universal table (z84 Remark (i)): failure of Type I at p is avoidance of the classes −Div(4eb² + 1)
mod 4eb for every 4eb ≲ p. That is a covering/sieve question whose usable outputs (large sieve, exceptional sets,
STATUS §1A) average over p (B6); at one p the moduli run up to p and nothing forces coverage. Two linked cells
(the Type II cofactor ≡ −1, the Type I cofactor ≡ −1/p) do not combine into one fixed-modulus condition. Stopped here.

## 7. Replay
```
uv run --offline --no-project python scripts/z107_free_typeI.py 409 577 5569 9601 2521 3361 21841 76441 131 241 1201 9 25 49 121 225 105 4545
cd scripts && uv run --offline --no-project python z107_free_anchor.py 40000 && cd ..   # data/z107/free/anchor_40000.txt
uv run --offline --no-project python scripts/z107_free_levels.py 409    # and 2521
uv run --offline --no-project python scripts/z107_free_thue.py 40000    # data/z107/free/thue_40000.txt
```
