# Opus hostile review — z98 INDEX R1a

**Assigned commit:** `f8459c6d1` (`notes/z98/INDEX.md`, `scripts/z98_index.py`). These files are byte-identical at the review base `55089cd52`.
**Reviewer:** Claude Opus (cross-lab reviewer of Astra work), 2026-12-13.
**Dependencies relied on:** `DEDEKIND_ES.md` Thm 4.5 / Cor 4.6 (five-slice theorem, previously reviewed; not re-derived here except as noted), `notes/z91/AMPLIFY.md` §13 (CRT mark), quadratic reciprocity / Jacobi symbols, Tutte's directed matrix-tree theorem, and Chebotarev.
**Verdict (summary):** All PROVED statements in §§1, 3 and 4 check out. I found no mathematical error. The §2 EVIDENCE replays exactly with an independent engine and extends cleanly. Triage NULL with STATUS delta `none` is correct; no promotion to STATUS is warranted. There are three optional precision fixes (O1–O3) and one scope observation (S1) that the note should state explicitly. No candidate ES proof or disproof is involved.

## 1. What I checked by hand (§§1, 3, 4)

**§1 rows and digits. Correct.**
- `d=gcd(g,x+1)=gcd(g,y+1)` holds because xy≡1 mod g, so l|g and l|x+1 imply y≡−1 mod l.
- There are (p−1)/4 rows: ±1 are residues because p≡1 mod 8, and m=m⁻¹ only for m=±1.
- The identity a+xb=pdi follows from h | xy−1=pdh, xs≡i (mod h) and yi≡s (mod h). The bounds 0<a<x and 0<b<y use h≤g<x<y, where g<x because y<p.
- Exactly one of a,b is negative, because a≡−xb (mod p) and χ(−1)=1.
- Orientation reversal sends i↦s and swaps (a,b). I checked this directly.
- The CRT mark i₀=−((x+1)/d)/p mod h is a unit. If a prime l divides h and (x+1)/d, then ld | gcd(g,x+1)=d, a contradiction. The labels {pdi} are therefore exactly the nonzero multiples of pd·i₀ in ℤ/pg. The CRT solution of z91 §13 automatically has t≡0 mod d, which matches the note.
- Boundary h=1, g>1: j,k≥2 and p=gjk−j−k. This is the HJ word [[j,g,k]] with A=x and Jacobi symbol −1, so Thm 4.5 applies. For g=1, x | p+1 gives the λ=2 boundary.

**§3 determinant.** L = D − A restricted to the unpaid rows, where D has diagonal h−1 (one per mark). Row-wise multilinear expansion is the standard directed matrix-tree argument, and det L counts acyclic one-arrow choices. Then det L>0 ⟺ every unpaid row reaches the boundary ⟺ empty remainder. **Correct.**

**§3 size bound. Correct.**
- In a closed W with r rows, the selected digits lie among the 2r distinct coordinates of W.
- No digit equals the global maximum, since a<x and b<y.
- Each value occurs at most twice per row, because a is strictly increasing in s and b in i (x,y>h).
- Hence h−1 ≤ 2(2r−1), which gives h≤4r. The bound is actually h≤4r−1.
- At the row with the smallest x, every selected digit is a b, giving h≤2r.
- An endpoint-closed singleton forces b=x for both i=1 and i=h−1, so h=2. That gives y odd, y=2x+1 and p | (2x−1)(x+1), with both factors <p. **Correct.**

**§3 height two. Correct.**
- h=2 gives g=2d. The coordinates are odd, so d is even, and u,v are odd by maximality of d.
- The digits are (x−1)/2 and (y−1)/2. If the target has even h, its coordinates are odd, so x≡3 or y≡3 (mod 4), hence 4|d. Since x+1=du and y+1=dv share d, both are ≡3 mod 4.
- From 2p=duv−u−v we get 2p≡−u (mod x).
- For each l|u, x≡−1 mod l and x≡3 mod 4 give (l/x)=(−1/l)(−1/l)=1.
- So −1=(x/p)=(p/x)=(−2/x). Since (−1/x)=−1, this gives (2/x)=1, so x≡7 (mod 8) and 8|d.
- The final identity is 4/p − 1/X = (u+v)/(2peuv) = 1/(2peu)+1/(2pev). **Correct.**

**§4 transfer matrices. Correct.**
- With z=−c, the digit is m=(tc−w)/h, so z′=−m=(tz+w)/h. This is [t w;0 h], and the inverse step gives [0 h;t w].
- Projective scalars are h or tz+w≡−hm, both nonzero mod p.
- A cycle with no inversion would strictly decrease the coordinate, so at least one inversion occurs.
- Positivity is preserved: V·(upper-triangular positive) = [0, hδ; tα, tβ+wδ]. Left multiplication by U or V then keeps q12, q21 and q22 positive. I checked this symbolically.
- The fixed-point equation γz²+(δ−α)z−β has A>0>C.
- The entry bound is the product of ∞-norms, ≤(2h−2)^l ≤ (8r)^r.
- Conjugation by J gives JMJ=[δ γ;β α], so the roots can consistently be taken at −x.
- The resultant claim is safe even without the leading-coefficient condition. A common root z₀ mod p puts (z₀³,z₀²,z₀,1) in the kernel of the Sylvester matrix, so p | Res. The Leibniz bound 24·B⁴ is valid. For p>24(8r)^{4r} we get Res=0 over ℤ, and since A,A′>0 the two polynomials have a common root in ℚ̄. **Correct.**

**§4 Chebotarev consequence. Correct.**
- Let p split completely in K = ℚ(ζ₈, √θ for every root θ of every polynomial in the box). Assume p ∤ A·C.
- Every root mod p is the reduction of some θ, which is a nonzero square. This contradicts χ(−c)=−1.
- The family has positive density and p≡1 (8). The note correctly says this does not give ES on the family.

## 2. Independent replay (own engine, `/tmp`, not committed; total < 90 s per run)

My engine differs from the author's in four ways:
- The character comes from a table of squares, not Euler's criterion.
- Inverses come from the recurrence table.
- The CRT mark is found by search over i, not by the closed formula.
- The remainder is computed by a reverse BFS from the boundary, not by iterated peeling.

Asserts in every run:
- a+xb=pdi, the digit bounds, the single negative digit, m·h=t·c−w, and (p−1)/4 rows.

| check | result |
|---|---|
| author's script (`timeout 120`, `ulimit -v 1e6`), 0.7 s | output identical to the note's description |
| crt / ends / all remainders at 17, 41, 73, 193, 241, 409, 577, 2521, 3361, 5569, 21841 | crt: 0,0,7,0,18,42,1,391,468,794,5186. ends and all: 0 everywhere (all skipped at 21841). Matches the author for every listed prime. |
| p=73 example (x=17, y=43, g=10, d=2, h=5, i=2 → (3,17)) | confirmed: a self-loop |
| p=577 example (x=89, y=389) | (g,d,h) = (60,30,2): confirmed, d≡6 mod 8 |
| sweep, **ends** rule, all 1029 primes p≡1 (8), p≤40000 | empty remainder everywhere; boundary nonempty everywhere |
| sweep, **all** rule, all 186 primes p≡1 (8), p≤6000 | empty remainder everywhere |
| boundary payment, p≤20000: 8235 rows with h=1, g>1 | every row satisfies the five-slice disjunction of Thm 4.5. The explicit triples for 4\|g, 4\|j, 4\|k were verified in exact rationals (6655 triples). Every g=1 row has x \| p+1. |
| height two, p≤30000: 1646 rows with h=2 | 59 have an even-h target; all 59 have 8\|d and the Type II triple verified exactly |
| endpoint-closed singletons, p≤5000 | none |
| §4 matrices on actual cycles of the interior all-mark graph | p=73 (≤3-cycles, 197), 409 (8460), 577 (12657), 2521 (2-cycles, 726). Every cycle has an inversion, positive off-diagonals, entries ≤ the product of row sums, A>0>C, and a polynomial vanishing at −x₀ mod p after J-conjugation. In 303 pairs, resultants of different loops at the same base row are ≡0 mod p. |
| controls 4/n, 8/n for n=11, 17, 131, 241 (separate exact-Fraction search) | same 4/n triples as the author; 8/n: none for all four. Sanity: my search finds 8/13, 8/15, 8/233 and 5/241. |

## 3. Findings

**No errors.** No required fixes.

**S1 (scope observation; I recommend stating it in §1 or §5).** The boundary is nonempty **⟺ λ(p)≤3 ⟺ the five X/e-slices of `DEDEKIND_ES.md` Cor 4.6 hold at p.**
- ⇐: a negative length-3 HJ word A=tu−1 has inverse tv−1 with g=t | A+1. Length 2 corresponds to g=1.
- Consequently, with all marks, "the entire set of unpaid rows is not closed" is *exactly* the open five-slice statement at p. The INDEX target (no nonempty closed interior, i.e. det L>0) is strictly stronger than that.
- The note half-says this ("the entire negative permutation would be closed in the absence of a boundary"). It should say outright that the mechanism cannot be weaker than λ(p)≤3 for all p≡1 (8). DEDEKIND records that statement as EVIDENCE to 10⁶ only.
- This does not refute anything. It locates the target precisely and confirms the honest NULL triage.

**O1 (optional sharpening of §3, height two).** The argument actually gives an exact dichotomy:
- For h=2, d≡2 (mod 8) is impossible. If u≡1 (4) then x≡1 (8), and if u≡3 (4) then x≡5 (8); both contradict (p/x)=−1 via (u/x)=(−1/u) when x≡1 (4).
- d≡4 (mod 8) is also impossible: the note's own argument forces x≡7 (8), but x+1=du≡4 (8).
- So **h=2 ⇒ d≡0 or 6 (mod 8)**. The Type II formula only needs 8|d, so every h=2 row with 8|d pays, whatever its target. When d≡6, the digits are even and the target has odd g.
- Data, p≤30000: d mod 8 = {0: 749, 6: 897}. Only 59 of the 749 paying rows are detected by the "even-h target" criterion.

**O2 (wording).**
- §3 can state h≤4r−1.
- §4's Consequence should repeat "closed under **all** marks". The h≤4r input, and hence the box, needs it; §1's closure is relative to a chosen mark family.

**O3 (§2 evidence presentation).** Erasure is monotone in the mark family: more arrows give a larger erased set. So an empty endpoint remainder implies an empty all-mark remainder. The `all` lines add information only at 17, 41 and 241. Optional.

## 4. Per-result verdicts

| result | verdict |
|---|---|
| §1 digit identities, CRT identification, boundary payment (rel. Thm 4.5 / Cor 4.6) | correct, PROVED |
| §3 det L ⟺ empty remainder | correct, PROVED (standard) |
| §3 h≤4r, no closed singleton (all marks or endpoints) | correct, PROVED |
| §3 height two → 8\|d → Type II | correct, PROVED; replayed (59/59); O1 sharpening available |
| §4 Lemma (quadratic, A>0>C, coefficient bound, shared root, resultant) | correct, PROVED; matrix mechanics replayed on real cycles |
| §4 Chebotarev consequence | correct, PROVED rel. Chebotarev; scope stated correctly (not ES on the family) |
| §2 EVIDENCE | replayed exactly; extended (ends: 1029 primes to 4·10⁴; all: 186 primes to 6000) |
| §5 falsifier screens | consistent. F1: no rows at odd squares (Jacobi ≡ 1). F2: numerator-8 controls confirmed. F4: 409, 577 and 5569 are in `star_prime_zeros.txt`/`gstar_zeros.txt` and have empty remainders. |

**Promotion:** none warranted. NULL is appropriate: this is a valid reformulation with a small-component exclusion, and the open part (no large closed component) is at least as hard as λ(p)≤3 (S1). At most, a FRONTIER §6 line could record the INDEX framing together with S1, if the director wants it.

## 5. Not checked
- I did not re-derive Thm 4.5 itself. In particular I did not independently re-derive the explicit Type I triples for the conditions 4|gk−1 and 4|gj−1; only the five-slice disjunction was checked for those rows.
- I did not compute the Chebotarev family or check its density numerically.
- I did not test the h≤4r bound on an actual closed W, because none exists in any tested data.
- I did not audit priority or novelty relative to z83 ES_JUGULAR §1, z95 INTERIOR §10 and Z62/Z63 beyond reading the note's own disclaimers.
- I did not use Lean.
