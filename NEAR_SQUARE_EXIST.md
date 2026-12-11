# NEAR_SQUARE_EXIST — near-square primes: from the hardness explanation towards existence (task O225, wave Z-b)

Status: checkpoint 1 (O225); hostile review R228 (`reviews/near-square-exist-review.md`): no FATAL; MAJOR D1–D4 and minors applied as '(R228 repair)' (author quiet). **ES is not solved here, nor any infinite case of it unless explicitly stated with a complete
proof.** Labels as in DISCOVERIES.md. Builds on NEAR_SQUARE.md ((J)55, R225), THREE_SQUARES.md ((J)53), DEDEKIND_ES.md
Thm 4.5 (the sign table). Memos BRAINSTORM/z2_*.md, scripts `scripts/z2_*`.

Notation. p ≡ 1 (mod 4) prime (p ≡ 3 (4) is trivial). A *word* is (t, u, v) ∈ ℕ³ with tuv − u − v = p;
A = tu − 1, A* = tv − 1, AA* = tp + 1, p + u = vA, p + v = uA*; χ(w) = (A/p) (= (A*/p)). Words are the same objects
seen from two sides:
* *t-side (level t):* divisors A | tp + 1 with A ≡ −1 (mod t) (then A* ≡ −1 (mod t) automatically);
* *u-side (u-level u):* divisors A | p + u with A ≡ −1 (mod u) (t = (A + 1)/u, v = (p + u)/A).

**Sign table (DEDEKIND_ES Thm 4.5, PROVED + CERTIFIED there).** For n ≡ 1 (mod 4): χ(w) = −1 ⟺ 4 divides one of
t, u, v, A, A*. (Re-checked: `scripts/z2_words.c` mode 1, all 34 913 178 words with u ≤ v of all 332 180 primes
p ≡ 1 (4) below 10⁷: 0 mismatches between (A/p) and the table.)

## 1. The u-side mechanism for every u (goal 1; PROVED)

**Prop 1.1 (u-side T1, all u).** Let p ≡ 1 (mod 4) be prime and u ≥ 1 with p + u = x² + y², gcd(x, y) = 1. Then every
word with this u (or with v = u) has χ = +1. If u is even there is no word with this u at all.
*Proof.* N := p + u = vA. Since gcd(x, y) = 1, every odd prime factor of N is ≡ 1 (mod 4) and 4 ∤ N.
*u even.* N is odd, so N ≡ 1 (mod 4) and u ≡ 0 (mod 4). Then A = tu − 1 ≡ 3 (mod 4), but A | N forces A ≡ 1 (mod 4):
no word. (Equivalently: by the table every word with 4 | u has χ = −1, so the u-level is "clean" only vacuously.)
*u odd.* N even ⇒ x, y odd ⇒ N ≡ 2 (mod 8) ⇒ u ≡ 2 − p ≡ 1 (mod 4).
– A odd: A ≡ 1 (4) (product of primes ≡ 1 mod 4), v = N/A ≡ 2 (4); tu = A + 1 ≡ 2 (4) ⇒ t ≡ 2 (4); A* = tv − 1 is odd.
  So none of t, u, v, A, A* is ≡ 0 (4).
– A even: A = 2A′, A′ ≡ 1 (4), so A ≡ 2 (4); v = N/A is odd with v ≡ 1 (4); tu = A + 1 ≡ 3 (4) ⇒ t ≡ 3 (4) (u ≡ 1);
  A* = tv − 1 ≡ 2 (4). Again none of the five is ≡ 0 (4).
By the sign table χ = +1. The v-side statement is the same argument with (u, A) ↔ (v, A*). ∎
CERTIFIED-style check (`scripts/z2_words.c` mode 1): all primes p ≡ 1 (4) below 10⁷: 1 358 527 words have p + u or
p + v a sum of two coprime squares; 0 have χ = −1; none of them has the flagged u (or v) even. Control: all odd squares
below 10⁶: 6 434 flagged words, all χ = +1 (as every word at a square).
So R225's "even u" gap closes trivially: for even u the hypothesis forces u ≡ 0 (4), and 4 | u is exactly the u-level
on which *every* word has χ = −1 — the hypothesis then says there are no words. This is the cleanest form of the
u-side mechanism: **at 4 | u, χ = −1 is free and the whole content is "p + u has a divisor ≡ −1 (mod u)"; p + u a sum of
two coprime squares kills that divisor (T1: p = m², u = 4 gives m² + 4).**

## 2. Sign fields: the complete classification of sign-clean levels (goal 2)

Both sides are instances of one situation: a *level quantity* N(m) = a·m² + b (a, b ∈ ℤ, a > 0) and a *level modulus* M,
words = divisors A | N(m) with A ≡ −1 (mod M), and for every odd prime r | A (r ∤ M automatically)
(r/p) = (−M/r)   [t-side: THREE_SQUARES Lemma 1.1; u-side: p ≡ −u (mod r) and p ≡ 1 (4)].
* t-side (n = m² + k): N = tn + 1 = t·m² + c₀, c₀ = tk + 1, M = t.  * u-side: N = n + u = m² + K, K = k + u, M = u.
(General Q(m) = Am² + Bm + C: 4A(tQ + 1) = tX² + E with X = 2Am + B, E = 4A − tΔ, so F = ℚ(√−tE); the same proofs apply
with the generic condition adapted; only Q = m² + k is worked out below.)
Define the **family field** F := ℚ(√−ab) (odd primes r ∤ 2ab divide some N(m) iff they split in F) and the **sign field**
  Σ_M := ℚ(ζ_M, √−M).
For an odd A coprime to M let σ_A ∈ Gal(Σ_M/ℚ) be its Artin symbol (ζ_M ↦ ζ_M^A, √−M ↦ (−M/A)√−M). Then
(i) A ≡ −1 (mod M) ⟺ σ_A|ℚ(ζ_M) = complex conjugation c_∞ (for M ≤ 2 both sides are vacuous/true); (ii) χ(A) = ∏_{r|A}(r/p) = (−M/A) = σ_A(√−M)/√−M.
So **an admissible odd A has χ(A) = −1 ⟺ σ_A = c_∞|Σ_M** — the "Frob = c_∞" of (J)50, now with the level field attached. (R228 repair D6: cf. (J)50 = BRIDGE_WORLDS §3,
where genus failure on 2-group slices is "an odd quadratic character is 1 on every q | M" — the pointwise form below in
another guise — and O230 Prop C, which encodes the sign by √p instead of √−M; the p-independence of Σ_M is what is new.)
Call m *generic* if m and b have no common ODD prime (u-side, b = K; t-side, b = c₀). (R228 repair D1: was gcd(m, b) = 1,
which for k ≡ 1 (4) excludes every m on every odd level — m is even and b is even there — making (b) vacuous and the
"iff" below false; the proof only uses odd primes.) Then every odd prime r | N(m) is prime
to ab (r | b, r | N ⇒ r | m; r | t ⇒ r ∤ tn + 1) and hence splits in F.

**Theorem 2.1 (sign-field criterion; PROVED).** Let n(m) = m² + k with k ≥ 1 (so F is imaginary), level (side, M) as above.
(a) If F ⊄ Σ_M, there is a set of primes r of positive (Dirichlet) density with σ_r = c_∞ on Σ_M and r split in F; for each such r
and every m in one of the two residue classes mod r with r | N(m) (all large m in those classes), the level carries the
word with A = r (resp. A* = r) and χ = −1. In particular the level is NOT sign-clean on a positive density of m-classes,
and these classes can be chosen inside any m-class C (CRT, r ∤ modulus of C). (R228 repair: by CRT the m avoiding all these
classes have density ∏(1 − 2/r) = 0, so the level carries a χ = −1 word for a density-1 set of m.)
(b) If F ⊂ Σ_M, then for every generic m, every word at this level with A odd has χ = +1.
*Proof.* (a) F and Σ_M are abelian; F ⊄ Σ_M ⇒ Gal(FΣ_M/ℚ) = Gal(F/ℚ) × Gal(Σ_M/ℚ) restricted appropriately, so
(1, c_∞|Σ_M) is an element; Chebotarev. Then r ≡ −1 (mod M), r | N(m) on two classes mod r, χ(r) = (−M/r) = −1;
u = (r + 1)/M (t-side) or t = (r + 1)/u (u-side), and the cofactor ≥ 1 for large m.
(b) Every odd prime r | A divides N(m), is prime to M (A ≡ −1 mod M) and, m generic, splits in F; so
σ_A = ∏σ_r^{e} ∈ Gal(Σ_M/F). If χ(A) = −1, then by (i)–(ii) σ_A = c_∞|Σ_M (Σ_M = ℚ(ζ_M)(√−M)), so c_∞ fixes F —
impossible for F imaginary. ∎
*Reading.* T1 (k = 0): F = ℚ(√−M) ⊂ Σ_M at every level, so c_∞ is forbidden everywhere. The deformation k ≠ 0 moves F;
a level stays sign-clean exactly when the moved family field still sits inside the level's sign field. The obstruction
is always the same: an admissible χ = −1 divisor is "Frobenius = complex conjugation", and an imaginary F refuses it —
positivity once more ((J)52).

**Corollary 2.2 (t-side: Prop 4.1 is also the admissible classification; PROVED).** For n = m² + k, k ≥ 1: F = ℚ(√−tc₀)
⊂ Σ_t ⟺ c₀ = tk + 1 is a square. Hence every level t with tk + 1 ≠ □ carries an *admissible* χ = −1 word (A a prime
r ≡ −1 mod t) on a positive density of m-classes inside any class C; the levels with tk + 1 = □ are clean (Prop 4.1(a)).
*Proof.* ℚ(√−t) ⊂ Σ_t, so F ⊂ Σ_t ⟺ ℚ(√c₀) ⊂ Σ_t ⊂ ℚ(ζ_{4t}). Then sqfree(c₀) has no odd prime outside t; as
gcd(c₀, t) = 1, c₀ ∈ {s², 2s²}; c₀ = 2s² forces t odd and √2 ∈ ℚ(ζ_{4t}), impossible. ∎
(So on the t-side "clean" and "sign-clean" coincide; the novelty is (a): uncleanness is *admissible* on a full class.)

**Corollary 2.3 (u-side classification; PROVED for words with A odd).** For n = m² + k, k ≥ 1, u ≥ 1, write
K = k + u = f²K₀ (K₀ squarefree). The u-level is sign-clean at generic m (Thm 2.1(b)) iff
 (a) every odd prime of K₀ divides u, and
 (b) K₀ ≡ 3 (4): no condition; K₀ ≡ 1 (4): u ≡ 1 (4) or 4 | u; K₀ = 2K₁, K₁ ≡ 1 (4): u = 2u′ with u′ ≡ 1 (4), or 8 | u; K₀ = 2K₁, K₁ ≡ 3 (4): u = 2u′ with u′ ≡ 3 (4), or 8 | u;
otherwise it carries an admissible χ = −1 word on a positive density of m-classes (Thm 2.1(a)).
*Proof.* F ⊂ Σ_u ⟺ the character (D_F/·) is trivial on V := Gal(ℚ(ζ_{8uK})/Σ_u) = {c : c ≡ 1 (mod u), (−u/c) = 1}.
For c ≡ 1 (mod u) the value (−u/c) depends only on c mod 8, and the 2-adic image V₂ of V is {1, 5} (u ≡ 1 (4)),
(ℤ/8)^× (u ≡ 3 (4)), {1, 3} (u = 2u′, u′ ≡ 1 (4)), {1, 7} (u′ ≡ 3 (4)), {1, 5} (u ≡ 4 (8)), {1} (8 | u) [reciprocity:
(u/c) = (−1)^{(u−1)(c−1)/4} for odd u and c ≡ 1 (mod u)]. Write (D_F/·) = ∏_{q | K₀ odd}(·/q) × ψ₂ with ψ₂ = 1, (−4/·),
(−8/·), (8/·) according to K₀ ≡ 3 (4), K₀ ≡ 1 (4), K₀ = 2K₁ with K₁ ≡ 1, 3 (4). V is "≡ 1 mod u" at odd primes and V₂ at 2
(CRT), so triviality ⟺ (a) and ψ₂|V₂ = 1, which is (b). ∎
In field language: **u-level sign-clean ⟺ √−(k + u) ∈ ℚ(ζ_u, √−u)**; T1 is k = 0. Examples (k = 24, the hardest offset
of NEAR_SQUARE §5): u ∈ {1, 3, 8, 12, 24, 25, 26, 30, 40, 48, 51, 57, 72, 74, 76, …} — e.g. u = 3 (K = 27 = 3·3²),
u = 26 (K = 50, K₀ = 2, u′ = 13), u = 30 (K = 54, K₀ = 6, 3 | 30, u′ = 15 ≡ 3). Only u = 1, 25, 12, 40, 57, 76 (K a square)
are R225's "p + u a sum of two coprime squares"; the rest are new u-side sign-clean levels, and most of them are
*not clean* in the sense of THREE_SQUARES (primes r | p + u with (r/p) = −1 occur) — the admissibility A ≡ −1 (mod u)
is what makes them sign-clean. (t-side, k = 24: t ∈ {1, 2, 5, 7, 12, 15, 22, 26, 35, 40, 51, 57, …} = {(c² − 1)/24}.)

**Remark 2.4 (even A; M odd).** Thm 2.1(b) is about odd A; even A occur only for odd M. For the t-side the clean levels are
clean prime by prime (Prop 4.1(a) incl. the prime 2 when (2/p) = 1), so nothing changes. For the u-side with u ≡ 3 (4),
F ⊂ Σ_u ⊂ ℚ(ζ_u) and the argument extends (PROVED): A = 2^a·A₀ gives σ_{A₀}|ℚ(ζ_u) = σ_{−2^{−a}}, which must fix F; for
a even this contradicts c_∞|F ≠ 1, for a odd it forces 2 inert in F, and then N ≡ 4 (8) gives A = 2A₀ with v ≡ 2 (4),
t odd, A* odd, so χ = +1 by the sign table. For u ≡ 1 (4) (K odd, N ≡ 2 mod 4, a = 1) the even-A words are not covered by
the proof: EVIDENCE only (next paragraph).
(R228 repair D2.) Scope: everything in this remark needs k ≡ 0 (mod 4) (so K resp. c₀ is odd; "N ≡ 4 (8)" uses K odd; on
the t-side tk + 1 = c² with t odd forces 8 | k, hence (2/p) = +1). For k ≡ 1 (4) the odd levels are sign-clean only for
odd A: with the repaired genericity, even-A χ = −1 words do occur there — t-side k = 1, t = 3, p = 37, word (3, 1, 19),
A = 2; u-side k = 9, u = 3, p = 109, word (1, 3, 56), A = 2 (`scripts/review_r228_evenA.py`).
**u ≡ 1 (4), K odd: PROVED (R228).** N ≡ 2 (4), A = 2A₀, t ≡ 3 (4), v odd, so χ = −1 ⟺ 4 | tv − 1 ⟺ v ≡ 3 (4). From
vA = N, A ≡ −1 (u): v ≡ −N (mod u); Cor 2.3 gives K₀ | u, and every prime of v splits in F. If K₀ ≡ 3 (4):
χ_F(v) = (v/K₀) = (−m²/K₀) = −1, contradiction — no even-A words. If K₀ ≡ 1 (4): 1 = χ_F(v) = (−1/v)(v/K₀) = (−1/v), so
v ≡ 1 (4) and χ = +1. Hence for k ≡ 0 (4) Cor 2.3 classifies ALL words (brute force `scripts/review_r228_evenA2.py`:
3 905 even-A words on 85 predicted-clean levels, k ≡ 0 (4) ≤ 60, u ≤ 150, 0 with χ = −1).

EVIDENCE (`scripts/z2_classify.py SIDE k-list MAXL MMAX x`: Thm 2.1's group criterion vs brute force over all m ≤ 500
with n ≡ 1 (4), gcd(m, b) = 1, all words incl. even A, χ from the sign table; n need not be prime): k ∈ {1, 8, 9, 16, 24},
u ≤ 80 and t ≤ 60: predicted sign-clean = empirically sign-clean in every case; the 14 levels predicted dirty but not yet
dirty at m ≤ 500 all became dirty by m ≤ 3000 (the first suitable prime r is large). (R228: with gcd(m, b) = 1 the odd
levels at k = 1, 9 have no admissible m, so that part of this comparison was vacuous; R228's independent rerun with the
repaired genericity, `scripts/review_r228_signfield.py 1,4,8,9,16,24 100 80 300`, χ = Jacobi(A/n): 0 predicted-clean levels
with an odd-A χ = −1 word.) Without the gcd restriction the
predicted-clean levels show χ = −1 exactly at non-generic m (e.g. k = 24, u = 25, m = 63 = 7·9, 7 | K = 49).

**Pointwise form (PROVED; the proof of Thm 2.1(b) uses only the one m).** For a single prime p ≡ 1 (4) and level u:
if some imaginary quadratic F ⊂ Σ_u splits every odd prime factor of p + u, every word with this u and A odd has χ = +1
(and likewise for the v-side with A* odd). R225's "p + u = m² + s²" is the case F = ℚ(i) (u ≡ 1 (4)). By Cor 2.3 the
admissible F are ℚ(√−K₀) with K₀ | 2·rad(u_odd) satisfying (b) — a finite list per u.

## 3. Hardness: how much of the near-square gradient is u-side genus cleanness (EVIDENCE)

`scripts/z2_hardness.c LO HI` (all words, u ≤ v with multiplicity) flags a word if its level is t-clean (ns_census
definition) or *u-genus-clean* (pointwise form above, at u with A odd or at v with A* odd); `scripts/z2_hardness_an.py`
computes within-cell residuals exactly as NEAR_SQUARE §5 / R225 (cells: p mod 8, (r/p) for r ≤ 31, lnr; 2 048 cells).
* Check of the pointwise theorem: all primes p ≡ 1 (4) in (10⁵, 10⁶): 5 570 014 words (= ns_census), 432 677 t-clean,
  481 272 further words u-genus-flagged (8.6 % of all words; R225's two-squares subclass was 0.9 %), **0 flagged words
  with χ = −1**. (Range 5–2·10⁵: 98 124 flagged beyond clean, 0 with χ = −1. Range (10⁶, 10⁷): 293 005 primes, 63 398 127 words,
  5 287 430 flagged beyond clean, 0 flagged words with χ = −1, 0 χ = −1 words on t-clean levels.)
* Residual of N₋/(N − Ncl) → N₋/(N − Ncl − Nfl) by K0 = p − ⌊√p⌋²: [10, 17): −0.0235 → −0.0014; [17, 30): −0.019 → −0.015;
  [30, 100): −0.0093 ± 0.0014 → −0.0059 ± 0.0013; [100, 300): −0.0045 ± 0.0008 → −0.0025 ± 0.0007; ≥ 300: +0.0022 → +0.0013.
  (R228 repair D5: the share removed is bin-dependent — 94 % at [10, 17), 23 % at [17, 30), ≈ 40 % at [30, 300); at K0 = 1 the
  correction overshoots, −0.0081 → +0.0159 ± 0.0083, and K0 ∈ [2, 5) does not move, −0.0112 → −0.0110; reproduced by R228.)
  So u-genus cleanness removes roughly 40 % of the beyond-t-clean gradient in the two best-populated bins (R225's
  two-squares mechanism: ≈ ¼ at K0 < 30). It does not remove all of it: K0 ∈ [5, 10) stays at −0.036 ± 0.006 and K0 = 24 at
  −0.058 (36 primes). The flagged fraction itself is higher at small K0 (within-cell residual of Nfl/N: +0.021 at [10, 17),
  +0.003 at [30, 100), −0.001 at ≥ 300), as Cor 2.3 predicts (p + u = m² + (K0 + u) with K0 + u ∈ K₀·□ for small K0).
* Assessment: the "hardness of near-squares" is, to a large part, *u-side* T1 deformed into genus theory of
  ℚ(√−(K0 + u)) inside the sign field ℚ(ζ_u, √−u). The remainder is not explained by any genus-level condition tested
  here (candidates: non-genus — Rédei/4-rank — cleanness, c_∞ ∉ ⟨σ_r⟩ but ∈ ⟨σ_r⟩·G², and the even-A words).

## 4. Towards existence on the family (goal 4): what the sign field allows, and where every attempt ends

**4.1 Galois form of ES-five (PROVED, from §2).** For p ≡ 1 (4): ES-five(p) holds iff for some u ≥ 1 the integer p + u has
a divisor A with A ≡ −1 (mod u) and χ = −1; for odd A this is **σ_A = c_∞ in Gal(Σ_u/ℚ)**, Σ_u = ℚ(ζ_u, √−u). For
p = m² + k every odd prime of p + u = m² + K is split in F_K = ℚ(√−K) (generic m). So: sign-clean levels are those
with F_K ⊂ Σ_u (Cor 2.3), and every other level is a *Chebotarev lottery*: one needs a sub-product of the Frobenii of the
prime factors of m² + K equal to c_∞.

**4.2 Single-level forcing gives only boundary words (group lemma PROVED, elementary; its application below is
Assessment — R228 repair D3: it presupposes that every Frobenius pattern of the prime factors of N(m) compatible with
σ_N is realised in every m-class, an unproved Chebotarev-in-polynomial-values statement, and "mechanism" is undefined).** Let G be a finite abelian group, x ∈ G, and
call x *forced by s ∈ G* if every finite multiset of elements of G with product s has a sub-multiset with product x.
Then x ≠ 1 is forced by s iff x = s (take the one-element multiset {s}). (When F ⊄ Σ_M the Frobenii of the prime
factors of N(m) range over all of G by Chebotarev, so restricting the multisets to "admissible" Frobenii does not help.) Applied to G = Gal(Σ_u/ℚ) (or Gal(Σ_t/ℚ)) and the
prime factors of N: the only χ = −1 word that a congruence condition on N(m) can *force* is A = N itself (v = 1 on the
u-side, the cofactor on the t-side), i.e. σ_N = c_∞ (σ of the part of N prime to the conductor of Σ_M; R228) — and σ_N is a function of m modulo a fixed modulus. For
|Gal(Σ_M/ℚ)| = 2 (M ∈ {1, 2, 3, 4} on either side) "some prime factor has σ_r = c_∞" is forced by σ_N = c_∞; these are
Mordell's identities (e.g. t = 3: every odd A ≡ 2 (3) has χ = −1, forced iff v₂(3p + 1) is odd). So (Assessment) **every deterministic
mechanism working level by level is a congruence covering**, which NEAR_SQUARE Thm 2.2 / B1 bar on Z_k^□-classes. A deterministic
proof on the family must use the factorisation of some N(m) beyond its class — i.e. a moving modulus (H-A).

**4.3 Attempts with a moving level (iteration log; each is recorded with the exact reason it dies).**
(E1) *Algebraic factorisation of p + u.* u = (a + b)m + ab − k makes p + u = (m + a)(m + b). A word needs A ≡ −1 (mod u),
u ≍ m, A | (m + a)(m + b). With a + b = 1, a = 0: u = m − k, p + u = m(m + 1); A = m(m + 1)/v needs v ≡ −k(k + 1) (mod u),
v ≤ m(m + 1)/(m − k − 1) ≈ m + k + 2 (R228 repair: was "v < m"), so for m > k² + 4k + 3 only v = m − k² − 2k and v | (k² + 2k)(k² + 2k + 1): finitely many m. General A = d·d′ (d | m + a, d′ | m + b) is a
lottery of probability ≍ τ(m + a)τ(m + b)/m. Dies: moving modulus of size m, divisor lottery (B2).
(E2) *Level from the factorisation of m.* For r | m: (r/p) = (k/r), so the primes of m have *known* signs (the near-square
input!). A word with A = r needs r | tp + 1 ⟺ r | tk + 1 and t | r + 1; then tk + 1 = jr with j ≤ k + 1 and
(jr − 1)/k | r + 1, which bounds r ≤ k + 2 + O(1/j): only small primes of m — a congruence family. With composite
A = r·B the condition on B is again "a divisor of (tp + 1)/r in a fixed class mod t": lottery. Dies: B2.
(E3) *A near √p or near m.* A = m ± c divides p + u iff u ≡ −(c² + k) (mod A); admissibility u | A + 1 forces
u = m ± c − c² − k (small) with u | c² + k + 1, i.e. m = c² ∓ c + k + u with u | c² + k + 1: a thin set of m (≍ √X·log X
of the m ≤ X). Dies: thinness.
(E4) *Sieve picture (Assessment).* With A = r prime: m ∈ G_r := {m mod r : m² ≡ −k − u (mod r) for some u | r + 1 with
(−u/r) = −1} gives a word. |G_r|/r ≈ τ(r + 1)/(2r), Σ_r τ(r + 1)/(2r) diverges like log²R, so the m avoiding all G_r,
r ≤ R, have density → 0 (almost all m in every class); but Z_k^□ avoids every G_r (there (p/r) = +1 for all small r), so no
finite R suffices, and r must grow with m (B6 at a single m).
* Conclusion for goal 4 (Assessment, not a theorem): on p = m² + k (k > 0) the sign-clean levels are completely understood
  (§2), and on every other level the existence of a χ = −1 word is a Chebotarev lottery that no congruence, polynomial or
  single-level forcing decides. I found no mechanism that uses the difference p − m² = k beyond the genus layer: the
  near-square input (known signs (r/p) = (k/r) for r | m, and F_K = ℚ(√−(k + u)) for every u) is all *genus* information,
  and §4.2 shows genus information alone forces only boundary words.

## 5. CONJECTURE Y10-S "⊆" (goal 3): tools and an inconclusive first test

> **Erratum (z85):** The general inclusion sought here is false at `j=23`; see `notes/z85/FACTORS.md` §4 (PROVED rel. `MENU_STERILITY.md` Thm A). This does not decide equality at `j=8`.

**5.1 The Type I (1,0,1), Λ = 1 families form a 3-parameter set (PROVED, direct expansion).** For n = m² − j and rational
(x, α, λ) with c := −α·n(x) > 0, λ > 0 and κ := α/λ + λn(x)/α − 2x > 0, put
  a = λ(m − x) + α,  d = (m − x)/(4cλ) − 1/(4α²),  f = 4acd − n = κ(m − x),  b = (na + c)/f,  e = (4a²d + 1)/f.
Then f divides na + c and 4a²d + 1 in ℚ[m] (both vanish at m = x: n(x)α = −c and 4α²·(−1/(4α²)) = −1), so this is a
Type I polynomial family wherever it is integral; witness D = d, α_K = d(√j) = (√j − x)/(4cλ) − 1/(4α²). (Identities
re-checked numerically in `scripts/z2_split_cover.py`.) Every (1,0,1) Λ = 1 family with f non-constant is of this form (R228: verified symbolically incl. this converse,
`scripts/review_r228_family.py`) (x = root of f,
α = a(x)); the (0,1,1) shape has an analogous parametrisation.
**5.2 Where "⊆" is hard.** At an inert prime ℓ of K = ℚ(√j), m ∉ Z_K⁺ at ℓ means n(m) is a non-residue mod ℓ — the Mordell
setting. For ℓ ∈ {3, 5, 7} classical congruence families (Mordell 840) cover these classes (R228 repair D4: was "ℓ ≤ 13";
at ℓ = 11, 13 coverage is open — POINTWISE_MORDELL13B Thm 3.1 leaves 6 classes mod 720720, 13E's x** survives all ET
classes of T-level ≤ 161050 — and at 17 it is CONDITIONAL, M17), and for primes ℓ ≥ 2³² there are sterile
r-generic Mordell points ((J)54): no finite set of congruence families covers all n that are non-residues at ℓ and
residues below ℓ. So "⊆" at large inert ℓ may require (R228 repair D7: was "requires"; it is not shown that the closure of
{m² − j : m ∈ Z_K⁺ away from ℓ} contains a sterile point of (J)54) *polynomial families in m* to cover classes that no congruence
family in n covers — a genuinely new B1-escape claim; Y10-S is better restricted for now to split and ramified ℓ, where
the j = 8 evidence lives (7-adic: m ≡ 4 (7) is covered only by escaping families).
**5.3 First test at the split prime ℓ = 17 (j = 8; inconclusive).** `z2_split_cover.py 8 17 200000 1` searches the
5.1 families with {2, 3, 7, 17}-smooth parameters (200 000 parameter triples, |x| ≤ 12): only 12 are valid with
denominators dividing 8·2856, and none covers any of the 15 target classes (m ∈ Z_K⁺ at 2, 3, 7; all residues mod 17).
So the shape-(1,0,1) grid is far too thin to probe 17-adic coverage; a test needs a search organised by target class
(e.g. interpolate families through actual Type I solutions of primes in the target class — note that through a given
solution only finitely many 5.1-families pass, by a degree count in x). NOT DONE.
