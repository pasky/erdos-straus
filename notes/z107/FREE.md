# z107 FREE — independent Claude direct attack on ES at all hard primes (fourth origination slot)

```
Result: no proof, no disproof. Five fresh mechanisms screened; the pressed one (mod-p small-value forcing, a
        two-squares/Thue analogue) fails at its first step: prime-to-p square-root lattices mod p exist only on the
        χ_p = +1 side, where no Type I level lives; the Type II mod-p lattice is degenerate (p ramified) (§4). No new lemma survives as new.
Label: Assessment (screen §2, §4.3) + PROVED (elementary: L2′ §4.1, §4.2 dichotomy); L1 is prior (§0.1 item 3)
Scope: ordinary ES at primes p ≡ 1 (mod 4), mainly p ∈ 𝔐; nothing proved or disproved about ES; §3 data are for the
       restricted families stated, p ≤ 40 000 only, author scripts plus independent checks detailed in R3
Review: Astra hostile review of checkpoint 1 (d13efb7a3), `data/z107/xreview/REVIEW_FREE_ASTRA.md` at 0f3f254ad:
        REJECT as written / NULL retained; all its corrections applied below (§0.1). Astra R2 review of checkpoint 2
        (`REVIEW_FREE_R2_ASTRA.md` at 7a3375946): all required fixes applied in checkpoint 4 (§§2, 3, 4.0, 4.2, 4.3, 5, 6,
        scripts thue/levels/typeI). Astra R3 at f986b8d62 (`REVIEW_FREE_R3_ASTRA.md`): ACCEPT WITH SCOPE FIXES, applied and verified (`REVIEW_FREE_FIXES_ASTRA.md` on 11186ab54).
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
| B | F_p inverse map d ↦ d̄ (least positive inverse) with hit test k := (dd̄ − 1)/p > 0, 4 ∣ k, k ∣ d + 1, k ∣ d̄ + 1 | (★) with b, c ≥ 2 only (§0.1 item 5); FRONTIER §2.1 SL₂ form; z106 territory | not pursued (overlap) |
| C | Machin/Størmer: on the slice (p + √−c)(1 + m√−c) = −D + (pm+1)√−c = D(−1 + w√−c); so arg(p + √−c) + arg(1 + m√−c) = π − arctan(w√c), i.e. the three angles arctan(√c/p), arctan(m√c), arctan(w√c) sum to π | for p ∤ c: ideal (D, p + √−c) with quotient ℤ/D (z84 Thm 2; Type II analogues `Z60_RAYCLASS.md` L1, `COMPOSITION_ES.md` 5.1); least-nonresidue anchoring is z84's I_q | B2 in ideal clothing |
| D | Zagier/parity on {kbc − b − c = p} | unique swap fixed point (1, 1, p+2) has k ≡ 3 (4) | parity of the 4 ∣ k part is always even (§0.1 item 8); P0 of `Z62_PARITY.md` |
| E | disproof mechanism | genus layer = z84 Thm 3 (one specified character); slices can carry further real-character obstructions (§0.1 item 6) | no obstruction ruling out a prime found |

## 3. Data (restricted families; EVIDENCE, exact finite runs, independent R3 checks of the slice and I_q)
* **Search completeness (PROVED, for the slice scripts).** Orient a slice solution with m ≤ w. Then
  4jmw = n(m+w) + 1 ≤ 2nw + 1 gives 4jm ≤ 2n + 1/w, so D = 4jm − n ≤ n + 1 (D ≥ 1 since D·w = nm + 1). Hence every
  unordered slice solution appears among D ∈ [1, n+1], D ≡ −n (mod 4), m | (D+n)/4, D | nm + 1, gcd(m, w) = 1
  (gcd(D, n) = 1 is automatic from D | nm + 1); counts are of such oriented hits. For w>m, the reverse orientation has
  D′=(nw+1)/m>n and cannot equal n+1 by parity. Checkpoint-2 code used D ≡ 3 (4), correct only for n ≡ 1 (4); fixed.
* Slice r = 1 on the 108 primes of 𝔐 up to 40 000: empty only at **2521**; the least-nonresidue field t = q occurs (as
  squarefree part of the slice level j) at 73/108 and is that of the least level at 63/108
  (`data/z107/free/anchor_40000.txt`). At 409 the slice misses level 7 = q, but general Type I (z84 (I.b)) has level 7;
  at 2521 general (I.b) has level 11 = q (`scripts/z107_free_levels.py`; hits (e,b,m,d) = (7,3,11,5) at 409 and
  (11,17,471,4) at 2521). Cutoff eb ≤ p suffices up to the swap b ↔ t: orienting b ≤ t, 4ebd = p(1 + b/t) + d/t ≤
  2p + 2 since d ≤ b + t. With the (I.b) **parameter** e fixed to q and b ≤ (p+1)/(2q), I_q is nonempty at **99/108**
  (`data/z107/free/thue_40000.txt`, regenerated after audit R2; checkpoint 2's "0" there was an unrun counter).
  The normalized level can be q·gcd(b,t)², e.g. 99 for (b,t,d)=(9,1851,12) at p=4729, q=11 (R3).
  This is distinct from the slice kernel test. I_q is one arm of z84's II₁ ∪ I_q; only the union has just the
  single zero at 3361 up to 10¹¹ (STATUS §1F).

## 4. The pressed mechanism: small-value forcing from a mod-p lattice

### 4.0 Idea and the tie it was meant to force
Two-squares template: (i) a congruence holding on a **lattice** Λ ⊂ ℤ² of covolume p, (ii) Minkowski/Thue gives a nonzero
v ∈ Λ in an origin-symmetric convex body of area > 4p, (iii) the value window (0, 2p) contains only the multiple p,
forcing equality. For (★) the window step (iii) is real on the positive box: k, b, c ≥ 1, 4 | k,
kbc − b − c ≡ 0 (mod p) and 0 < kbc − b − c < 2p force kbc − b − c = p. (Checkpoint 2 said "likewise" for Type I; that
was vacuous: in z84 (I), 4ebt − 1 = hp with p ≡ 1 (4) forces h ≡ 3 (4), so no (0, 2p) window exists, and the actual
relation also needs dh = b + t.) The intended tie to force: one lattice vector whose coordinates are the certificate
variables, with level and modulus read off from it. Missing: (i), and in addition the positivity/4 | k constraints are
not symmetric-convex conditions, so (ii) does not apply to them directly.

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
rp = x² + ty² with 1 ≤ r ≤ (4/π)√t (Minkowski on the ellipse x² + ty² ≤ R, area πR/√t; take R > 4p√t/π and
decrease to the endpoint by discreteness). Domain: p prime ≡ 1 (mod 4), integer t ≥ 1 with **p ∤ t** (so any root λ is
nonzero). On that domain they exist **iff (−t/p) = 1, i.e. (t/p) = +1**. (For p | t, λ = 0 gives pℤ × ℤ, e.g. t = p,
vector (0, 1) of norm p; such radicands are excluded from the comparison below.)
* **Type I.** Every Type I level e has (e/p) = −1 (z84 Thm 3(b); for the full-gcd d in the general product, §0.1 item 1).
  So no Type I level has a lattice Λ_e; conversely a unit t (p ∤ t) with a root has (t/p) = +1, and no Type I level
  equals t·□ (z84 Cor 3.1(i), quoted for nondegenerate p = u² + Dv² with p ∤ uv; u = 0, D = p is not an example).
  Among prime-to-p radicands, lattice-bearing and Type-I-level-bearing square classes are disjoint.
* **Type II.** The radicand is −ep with p ∤ e for a solution (z84 Thm 2: ideal (A, 1 + 2f√−ep)); p ramifies and the
  only root is 0, so the mod-p lattice is {x ≡ 0 (mod p)}. The sign −1 sits on **A** (z84 Thm 3(a)), not necessarily
  on the level e: p = 3361, (e,f,b,d) = (5,1,5,34) has (5/p) = +1 and (A = 99 / p) = −1. So there is no common sign
  obstruction on both kinds of *levels*; and the degenerate lattice merely fails to encode the A-class — this is not
  an impossibility theorem about other uses of its vectors.
* **Run** (`scripts/z107_free_thue.py 40000`): at all 108 primes of 𝔐 ≤ 40 000, √−q mod p does not exist (q the least
  prime non-residue), so the "Thue lattice for I_q" pivot is refuted by construction (no vector menu was tested);
  the separate parameter-e=q search is now actually run there (99/108 nonempty, §3). `data/z107/free/thue_40000.txt`.
* **T1.** (Corrected after audit: checkpoint-2 text "at N² every Λ_t exists" was false — e.g. −1 has no square root
  mod 9; Jacobi symbol +1 is not sufficient modulo a composite.) At odd N² the analogous lattice exists iff −t is a square
  mod N²; whether or not it does, no strict certificate exists (z84 Thm 3(c)). The mechanism never produces a
  certificate, so it proves nothing false at squares; it carries no T1-distinguishing step either.

### 4.3 Where it ends (Assessment)
A mod-p small-value argument needs a lattice on which the *certificate* congruence holds. L2′ removes the direct lines
of the (★) variety; §4.2 removes the square-root lattices for Type I (wrong character) and Type II (ramified). Other
lattices are not excluded by a theorem here. What is left is a congruence modulo the **moving** modulus (4eb, 4ef,
4ebd − p): the B2 tie, with no single lattice of covolume ≍ p to which Minkowski applies. Unioning over parameter cells
(k, b) with 4 | k and (k − 1)b − 1 < 2p: windows of length 2p/(kb − 1), total ≍ p log²p by harmonic summation, i.e.
≍ log²p expected hits in a random-residue model. This is a scale comparison only (`PARITY_AUDIT.md` Assessment 2.2):
a square-root-size upper bound for one box is not a lower bound on any error and not an estimate for the tied union. Compare z84 Thm 3: the sign −1 is on e in I and on A in II.

## 5. Falsifier table F1–F4

| screen | behaviour | label |
|---|---|---|
| F1 odd squares | strict certificates never (z84 Thm 3(c)), whatever the lattices mod N²; no certificate produced, so no false statement; slice run empty at 9, 25, 49, 121, 225 | PROVED (cited) / run |
| F2 numerator 8 | §4.1–4.2 are numerator-blind (for 8/p the even-parameter criterion is z84 Prop. 4, and the Type I sign condition applies to 2e after substitution, not automatically to e; the scripts do not solve 8/p); no positivity claimed, so 131/241 are not contradicted. Slice runs for 4/n at 131 (≡ 3 mod 4, outside Thm 3(b)): checkpoint-2 data used the wrong progression D ≡ 3 (4) there and is withdrawn; rerun with D ≡ −n (4), D ≥ 1 (script fixed after audit): 9 oriented hits, levels with (t/131) = +1 incl. t = 1, as expected off p ≡ 1 (4). 241: 4 hits, all (t/241) = −1 | Assessment / run |
| F3 composites | slice empty at 105, nonempty at 4545 (levels j = 26, 88, 148; squarefree kernels 22, 26, 37); no prime/composite separation claimed | run |
| F4 known zeros | Panel `data/z58/screens/`: (★) zeros 409, 577, 5569, 9601, 23929, 83449, 102001, 329617 (all ≤ 3.3·10⁵ of the 14) and 𝔊* zeros 37, 157, 1621, 4357, 12301, 23041, 26209, 60217, 98017. All 17 selected panel primes have a slice hit (first four in §7 command 1, remaining 13 in `data/z107/free/f4_panel_slice.txt`). Of those 17 plus 3361 (II₁ ∪ I_q zero; not a (★) zero — checkpoint 2 mislabelled it), 2521 (Type II b=1 miss, `B1_LINE.md`), 21841 and 76441 (three-cofactor exceptions, not U₇ zeros; z81 `S_U7_FORCE.md` §1), only 2521 misses. General Type I has parameter q at 409 and 2521. No positivity claimed, so no zero contradicts anything | run |

## 6. Bottom line and the one resumable question
No mechanism; NULL. The structural point (not new in substance, z84 Cor 3.1/Thm 3): for Type I, prime-to-p mod-p
square-root lattices live on χ_p = +1 and levels on χ_p = −1; for Type II the mod-p lattice is degenerate and the sign
sits on A. Assessment (not a necessary form for every argument): a small-value route would seem to need a lattice
modulo the certificate modulus chosen before p is used (e.g. in (b, d) modulo 4ebd − p); none is known.

### 6.1 Last lever checked (Assessment; restatement of z84 (I.b)+(II.b), not new)
At a shell point with **prime** m = 4ebd − p, 4ebd ≡ p (mod m) turns the two alternatives into m | 4eb² + 1 (Type I) or
m | 4eb² + p (Type II, since 4eb² + p ≡ 4eb(b + d) mod m). Here M=4eb, m≡3 mod 4, m≠p, so (m,M)=1.
The quotient relative to m is −p⁻¹ mod M in Type I and −1 mod M in Type II. Separately, by z84 Thm 1, without
requiring primality of the shell, ES(p) ⟸ for some (e, b), one of the two integers
4eb² + 1 (p-independent) or 4eb² + p has a divisor in the class −p, resp. −1 (mod 4eb). The Type I integer is the
p-independent universal table (z84 Remark (i)): failure of Type I at p is avoidance of the classes −Div(4eb² + 1)
mod 4eb for every 4eb ≤ 2p+2 by the orientation bound of §3. Known average estimates for this covering problem
(STATUS §1A) do not force coverage at a prescribed p.

### 6.2 Remark: one pair graph, two mod-4 labels (PROVED, elementary; prior)

See `FOREST_CONNECTIVITY.md` Thm 2.1 proof Step 2 and §2.3 and `POINTWISE_SPECTRAL.md` Lemma 2.3(a).
This restates z84 (I.b) at b = 1 and the (★) pair form.
For p ≡ 1 (4) consider all (K, u, b) ≥ 1 with Kub − u − b = p (the additive pair graph uB | p + u + B, label K).
(i) 4 | K is (★). (ii) If u, b are odd then K ≡ 3 (mod 4) (check the three residue cases of (u, b) mod 4). (iii) If
Kb ≡ 1 (mod 4) (for odd u, b this is b ≡ 3 (mod 4), by (ii)), then with e = (Kb − 1)/4 the triple (eu, eu(Ku − 1), pe(Ku − 1)) is a Type I solution of 4/p
(z84 (I.b) with level e, b_z84 = 1, m = b, cofactor K, d = u; direct check: p + b = u(Kb − 1) = 4eu). Conversely every
z84 (I.b) hit with b_z84 = 1 (m | 4e + 1, 4eu = p + m) gives (K, u, b) = ((4e+1)/m, u, m) with Kb = 4e + 1 ≡ 1 (mod 4). If ES(p) fails, **every** odd–odd edge must have both endpoints 1 mod 4.
An odd–odd edge with at least one endpoint 3 mod 4 suffices; we have no proof such an edge exists.
The exact-fraction check at 13, 409, 577, 2521, 3361, 5569, 9601, 21841 (`scripts/z107_free_oddpair.py`)
tests (iii) **only on odd–odd pairs**, counting eligible orientations. It finds none at 409 and 2521,
although (K,u,b)=(15,4,7) and (15,2,87) respectively work in (iii) with even u.
This is the closest thing to a lever found (mod-4 labels on one graph); it is a re-encoding and, by its use of
other-label edges, near the excluded donor lines — not pursued.

## 7. Replay
```
uv run --offline --no-project python scripts/z107_free_typeI.py 409 577 5569 9601 2521 3361 21841 76441 131 241 1201 9 25 49 121 225 105 4545
cd scripts && uv run --offline --no-project python z107_free_anchor.py 40000 && cd ..   # data/z107/free/anchor_40000.txt
uv run --offline --no-project python scripts/z107_free_levels.py 409    # and 2521
uv run --offline --no-project python scripts/z107_free_thue.py 40000    # data/z107/free/thue_40000.txt
uv run --offline --no-project python scripts/z107_free_typeI.py 23929 83449 102001 329617 37 157 1621 4357 12301 23041 26209 60217 98017   # f4_panel_slice.txt
uv run --offline --no-project python scripts/z107_free_oddpair.py 13 409 577 2521 3361 5569 9601 21841
```
