# Opus hostile review: z102 RECORD (R1a)

Assigned commit **4b11a14e1** (`git show 4b11a14e1:notes/z102/RECORD.md`, `git show 4b11a14e1:scripts/z102_record.py`).
Dependencies read: `notes/z99/RECORDS.md` at that commit (§§1–3, record definition, z99 §3 construction), `notes/z90/JOINT.md` §17
(priority check), FRONTIER line 1054 ((★) zero list). Reviewer: Claude Opus (cross-lab to the GPT author lane).

**Verdict.** No mathematical error found. §§1, 2, 4 are correct elementary proofs; the §3 theorem is correct relative to its stated
inputs; the §5 two-shell counterexample is correct and independently replayed. Triage **METHOD-CX, STATUS delta none** is right. A
one-line FRONTIER §6 entry (merged with the z99 RECORDS line, same root cause: payment is a divisibility, not an extremal property)
is warranted; nothing for STATUS. No required fixes; optional items in §7.

## 1. §1 "every b≤3 pays" — checked line by line, PASS
* Setup: `b=4Dah−p(a+h)`, prime to pah (b≡−ph mod a, p∤D), and payment ⇔ b|D. ✓
* b=2: p≡1 (4) gives a+h≡2 (4), so a≡h (4); D odd ⇒ 4Dah≡4 (8) ⇒ a+h≡2 (8). From `ph≡−2 mod a`, `pa≡−2 mod h`:
  χ(ah)=(p/ah)=(−2/ah)(h/a)(a/h). Case 1 mod 4: {1,1},{5,5} mod 8 ⇒ ah≡1 (8), (−2/ah)=1, reciprocity sign 1. Case 3 mod 4: {3,7}
  ⇒ ah≡5 (8), (−2/ah)=−1, reciprocity sign −1. Both +1, contradiction; hence 2|D. ✓
* b=3: a,h both odd would make the two sides of different parity ⇒ ah even, S odd, `pS≡−3≡5 (8)` ⇒ S≡5 (8). `(2/p)=1`,
  `(p/m)=(−3/m)(S/m)=(m/3)(m/S)` (S≡1 (4)), `(m/S)=(ah/S)(2/S)^v=(−1)^v` using ah≡−a² mod S, and `(ah/3)=(−1)^v(m/3)`. So
  χ(ah)=(ah/3); χ=−1 ⇒ a≢h mod 3 ⇒ 3|S ⇒ 3|4Dah ⇒ 3|D. ✓ Uses p≡1 mod 24 only (all six Mordell classes). ✓
* Corollary `Y²G≤4` ⇒ the budget-Y minimiser has x′<y′≤Y so n′<4, pays, and is a record (G_min(y′)=G_min(Y)). ✓ Strictly
  generalizes the determinant-one test of the brief (n=1, x≥y/2 gives y²G=y/x≤2).

**Replay** (my C, `b3.c`, minimal d per pair, all opposite pairs x<y≤4000): p=193,409,1129,2521,3361,12289,66529:
b=1/2/3 rows 4/10/0, 29/0/0, 6/14/16, 0/9/0, 13/4/0, 3/8/6, 8/3/0; **unpaid: 0** in every case.

## 2. §2 blocking lemma, strict/tie logic — PASS at all d
* Identities `T=dn=4XY−p(X+Y)`, `G/d=4−p/X−p/Y`, `yG=T/X`, `T=XY·G/d`, payment ⇔ T|XY, T≥q (χ(T)=−1, p∤T). ✓
* Lemma: y′≤y, G′≤G (one strict) ⇒ `T′/X′=y′G′<yG=T/X` (G>0) ⇒ X′>X when T′≥T. If d′≥d: reciprocal sum weakly increases,
  Y′<Y, `(X′−X)Y′≤(Y−Y′)XX′/Y<(Y−Y′)X` (X′≤Y′<Y) ⇒ X′Y′<XY ⇒ T′<T, contradiction. So d′<d and Y′≤(d−1)y. The
  `Y/X≤d/(d−1)` corollary follows from X<X′≤Y′≤Y(d−1)/d. ✓
* Consequence: a T_min row at d=1 admits no competitor with (y′≤y, G′≤G, one strict) ⇒ strict record and the unique minimiser
  at its y; the exact-tie argument (X′≥X from T′≥T, Y′≥Y from d′≥1, reciprocal sum cannot decrease ⇒ identical) is correct. ✓
* (R): complementary divisor lies in the same unit class (A·A′≡p² mod 4q); X<Y strict (X=Y would force χ(T)=+1); q|X,Y via
  4X=p+j≡0 (4q); p∤XY. Converse via q|X ⇒ q|pY ⇒ q|Y. ✓

**Replay** (my C, `blk.c`): all rows (x<y≤45, d=d_min…d_min+12) at p=193,409,1129,2521 and (y≤200, d≤d_min+3) at 193, (y≤220,
d≤d_min+2) at 409 — 2.0M+37M competitor pairs with y′≤y, G′≤G, one strict, T′≥T: **0 violations** of
(d′<d, X′>X, Y′<Y), 0 such blockers at d=1 or with Y/X≤d/(d−1); no d=1 exact ties with T′≥T other than identity.

## 3. §3 constructed family — PASS relative to inputs
* p≡π mod 4M² with π≡1 off 73, nonsquare at 73 ⇒ p≡1 (840), q=73 (reciprocity, p≡1 (8)). p≡1 mod prime-to-73 part of M ⇒
  log p≥(1−o(1))H, in particular p>H. The z99 §3 unpaid-prefix argument only needs `4ah|4M²` and the progression through π; the
  z99 drop construction only needs p≡1 mod 4s (73∤s), Y≤H. Dropping the ℓ-congruence is legitimate. ✓
* Class r (3 mod 4, −π mod 73) equals −p mod 292; `(−q/L)=−(L/q)=−(−π/73)=+1` (73≡1 (4)). Numerically checked for 558 primes
  L<20000 in those classes. ✓ Moduli coprime (L>H), Linnik on modulus 4M²∏L with log ≍ H ⇒ log p≪H. ✓
* Counting: ∏L≤exp((δ/4+o(1))H); subsets of size ≈m/2 give j≤p^{δ/8+o(1)}<p^{δ/2}, Y≥p²/(4j)>p^{2−δ}; distinct j ⇒ distinct
  X; count `exp((log2+o(1))m)`, and m≍H/log H≍log p/log log p (c_δ depends on Linnik's exponent). ✓
* Unpaid variant: ord(r mod 292) ∈ {8,24,72} for every admissible r (computed), and r³≢r (r≢±1 mod 73 as ±1 are squares). j≡3
  (4) keeps integrality; unpaid since T=q pays only through (R). ✓
* Not checked: the WILD §4 sterile-point/polynomial-triple exclusion itself (inherited from the reviewed z99 §3).

**Sanity replay of the (R) mechanism** at 83449 (q=13, j=10931): my sweep finds the d=1 row (23595,180128), T=13, as a **strict
paid record**, and its d=13 lift (1815,13856) as a strict paid record as well.

## 4. §4 proposition — PASS
`G=1/(xy)=4t/[y(p+j)]`, `jy=px+1>t` ⇒ G<4j/(p+j) ⇒ X′<2X ⇒ T′<2t≤4q; G′>0 and y′≤p/6 ⇒ d′≥4; unpaid ⇒ n′≥4 (§1);
χ(n′d′)=−1 ⇒ T′≥4q. Contradiction, so any strictly better competitor in the prefix (in particular the budget-y minimiser) pays. ✓
Example: my independent sweep at 66529 up to y=9426 gives 20 records, 7 paid, and the §4 row `(965,9426,19)`, n=1, T=19, is
itself the **strict paid record** at y=9426 (so the first alternative holds). The lift-one blocker `(18404,172767)` is unpaid
(13∤UV); that is consistent, since it lies beyond y=9426.

## 5. §5 two-shell counterexample at 42401209 — PASS, independently replayed
Independent sympy `factorint` (not the author's hard-coded factors): `p²+52=17·47·2250140831867`, `p²+92=3³·66587500913399`, all
cofactors prime; first negative characters 13, 23 (then 26, 29). All divisors j≡3 (4), j≤√N: exactly {47,799} and {3,27}; X,Y
match the table digit for digit. gcd(X,Y)=1,1,1,23. Only (23,27) pays. Type II at X (r|X², r≡−X mod j): 0 for all four; Type I at
X: 0 for j=47,799,3 and 6 divisors for j=27. All rows on the two shells (lifts d|gcd): (23,27,d=1) blocked by (13,47); (23,27,d=23)
(y=723777644724) blocked by (13,799). Completion criteria re-derived: both are exact and exhaustive (any completion of the slot U
has ≥1 p-slot among the other two since p∤lU). ✓ Scope wording is accurate. (z99 §4's census still gives this prime a paid all-d
record on some other shell.)

**2521 / 1129 claims** (my C++ sweep, different algorithm from the author's first-eligible-y engine — per-y cyclic predecessor in
two ordered sets, exact __int128 rationals, minimal d, ties counted; tail Y_max=p(p/2+1)/3+p+2 from the z99 §2 reduction x≤x₀,
4dx−p≥3): record/paid counts 193: 18/5, 409: 16/8, 1129: 27/8, 2521: 23/2, 3361: 31/14 — matching z99 §2 and the z102
assertions. At 2521 the paid records are exactly (27,43,38,2), (54,86,19,4), both T=76, j=1583; the T=11 rows j=15,3 at d=1
(y=106555, 530254) are strict unpaid records. Brute-force Type II check (all M with l/U=1/M+1/N) at the actual X of all 23
records: **none**. Exit example verified as an identity: `4/2521=1/638+1/55462+1/804199`. At 1129 the minimum of y²G over the
27 records is 4.875=39/8. ✓ The author's script also reruns green (0.5 s).

## 6. Prior scope / priority
Consistent with z99 (all-d definition with ties; z99 table reproduced). The (R) row is the standard Type I parametrization (also
used with a large prime q in `notes/z90/JOINT.md` §17 and as a sub-line of z84 I_q, which the note acknowledges); the new content is
the record protection via the minimum determinant and the two-shell masking. No overlap with an existing claim found. 83449 is on
the FRONTIER (★)-failure list (l.1054) and (R) holds there (checked).

## 7. Required / optional
**Required:** none.
**Optional:** (a) §0: the finite claims now have independent replay coverage (this file) — could be relabelled CERTIFIED for
the 1129/2521 record data and the 42401209 shells, stating engines. (b) §3/§0: name Linnik and PNT-in-AP as inputs in the theorem
line (as z99 did); note c_δ depends on Linnik's exponent. (c) §4 example: add that the d=19 row is itself the strict paid record
at y=9426. (d) §5: one clause that 42401209 does have a paid all-d record elsewhere (z99 §4 census), to pre-empt a misreading.
(e) Script: `small(1129)` prints but does not assert the record count 27.

## 8. Not checked
WILD §4 / ET Prop 1.9 / R17_WALK inputs; Linnik's constant; the F2 "replace 4 by 8" remark; the (★) status of 83449 beyond the
FRONTIER list; §6 pivot test (no claim made); no census extension.

## Appendix: replay core (`/tmp/opus_r1a/sweep.cpp`, not committed)
```
for y=2..Ymax: insert x=y−1 into S[χ(x)] keyed by (p mod 4x)/x;
  target t=(4y−p mod 4y)/y; x*=cyclic predecessor of t in S[−χ(y)];
  d=⌊p(x*+y)/(4x*y)⌋+1; n=4dx*y−p(x*+y); record if n/(x*y) ≤ running min (strict if <).
```
Commands: `./sweep p p(p/2+1)/3+p+2` (≤20 s each), `./blk p Y Dx`, `./b3 p 4000`, `m42.py` (uv --with sympy), all <90 s,
`ulimit -v` ≤ 4 GB.
