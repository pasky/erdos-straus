# Cross-lab hostile review (Opus) — `notes/z96/CONV.md` + `scripts/z96_conv.py` at 82ed3bd87

Assigned commit: `82ed3bd87f41b54959f9a17ed987817227562677` (Astra). Audited files read via `git show 82ed3bd87:…` (they are
byte-identical in this checkout). Dependencies checked: FRONTIER §2 CONV-II definition (`N_II`), `Z58_WILDCARD.md` §§1, F1–F4
table, `Z58_CONVF.md` Lemmas 1.1–1.3, `data/z58/screens/*`, `notes/z95/INTERIOR.md` §0/§8 header.

**Verdict: ACCEPT-WITH-FIXES (one minor required wording fix).** The headline METHOD-CX is correct as scoped. Triage
METHOD-CX → one FRONTIER §6 line, STATUS delta none: agreed. No ES proof/disproof claimed or implied.

## 1. What is claimed, and the logic

Claim: at p = 3529 (prime, ≡ 169 mod 840 ∈ 𝔐), with T = {17,31,37,89,179,181,307,509}, (i) every odd non-square
q ∈ [3, 3529) has an `N_II` answer `4abcd = a+b+qc` with gcd(abcd, ∏T) = 1; (ii) every one of the 24 ordinary triples
`4/p = 1/x+1/y+1/z` has a T-prime in xyz. Hence an adversary choosing one answer per q leaves a prime pool (letters' primes
∪ {p}) that misses T, so no multiplicative recombination of that pool can produce any ES triple at p.

The logic is sound: multiplicative recombination of pool primes (products/quotients, arbitrary reuse) yields only numbers
supported on pool ∪ {p}, so pool-support of x, y, z is **necessary** for any such synthesis; the certificate shows it fails.
The induction hypothesis "∀ q < p ∃ answer" gives the adversary the choice, so a method must succeed for every choice — the
adversarial choice is legitimate. The note correctly does **not** claim insufficiency of well-chosen/all answers,
additive constructions, new primes from a+b / k / fresh shifts, or any statement beyond a base interval containing 3529.

## 2. Independent replays (all ≤ 1 s, `ulimit -v 1000000`)

* **Author script** (`timeout 90`, 0.28 s): reproduces `Donors: prime 491, composite 1243`, 24 triples, cost multiset as stated.
* **Full ordinary triple census at 3529, independent C engine** (different method: loop x with 4x > p, 4x ≤ 3p, then every
  y ∈ [x, 2px/e], z = pxy/(ey−px), 128-bit verification of `4xyz = p(xy+xz+yz)`): **24 triples**, identical list, zero
  T-free, singleton multiplicities 17:11, 31:1, 37:2, 89:3, 179:1, 181:2, 307:1, 509:1, and two 2-hit triples ({17,509},
  {37,307}) — exactly as in §2. So each T-prime is the sole hit of some triple: the "each exclusion matters" claim holds.
* **Full donor census, two independent C enumerators** (A: (a,d,c) ↦ b = (cq+a)/(4acd−1), a ≤ b, bounds a²d ≤ abd ≤ (q+1)/3,
  c ≤ a+b ≤ 2b; B: x-parametrisation x ≤ (q+1)/3, k = 4x−q, ab | x, k | a+b), every solution checked against the equation.
  Both give **34 562** answers (a ≤ b) over odd non-squares q < 3529, of which **28 567** T-free; counts 491 prime /
  1243 composite non-squares; **no N_II zero** among them; **no odd square has any answer** (consistent with Lemma 1.3).
  Minimum T-free count per q is 1 (e.g. q = 3, 1465, 1981, 2641, 3105 [unique answer], 3255, 3361): the certificate never
  needs more than existence, and existence holds everywhere.
* **Scope probe (adversary is essential):** across *all* answers, every T-prime occurs in some letter (17: 3234 answers,
  …, 509: 11). So if the hypothesis supplied all answers at each q, this T fails — consistent with the note's explicit
  "not a no-go for well-chosen answers".
* **Optional extension (not claimed by note):** adding even non-square donors q < 3529 does not break the certificate: all
  have T-free N_II answers except q = 288, 336, which have **no** N_II answers at all (so contribute nothing). Even squares
  also have no answers in range.
* **Raw indices trivialise:** all 24 triples are supported on primes ≤ p, so pooling the indices q themselves would indeed
  pay; the normalisation by q is essential, as the note says.

## 3. Item-by-item checks of the text

* §1 identity `1/abd + 1/(qacd) + 1/(qbcd) = 4/q` ⇔ `4abcd = a+b+qc`: verified algebraically; no coprimality needed. ✓
* "Type II" for composite q: x = abd < q (from k ≤ a+b ≤ ab+1 ≤ x+1 ⇒ 3x ≤ q+1), so q ∤ x and q | y, z for **every** odd q,
  prime or composite. ✓ The note uses `N_II` (= FRONTIER's CONV-II object) as the donor notion, which is right. Note that
  primes(a,b,c,d) = primes(x, y/q, z/q) (c enters via y/q), so the result is unchanged if donors are read as ES triples
  normalised by q; and any **weaker** hypothesis (e.g. "some ES triple at q", a larger menu) leaves the adversary at least the
  same T-free choice, so the counterexample persists. ✓ (optional to say so.)
* Tie `4acd−1 | pc+a ⇔ 4acd−1 | p+4a²d` (multiply by 4ad, a unit mod 4acd−1; 4acd ≡ 1). ✓ "Conversely one needs ab | x" is
  cryptic but harmless (optional: spell out that a,b | x separately do not give an integral d).
* Script `targets`: p/4 < x ≤ 3p/4 ⇒ p ∤ x; `(ey−px)(ez−px) = (px)²` with both factors positive; divisors of p²x² are
  p^i·D, D | x², enumerated via i ≤ x and x²/i. Complete. ✓ (and independently confirmed by brute force).
* Script `donor`: k ≡ −q (mod 4), k ≥ 1 (q odd), b ≡ −a (mod k); bound k ≤ (q+4)/3 correct; existence is verified by assert. ✓
* 3529 ≡ 169 (mod 840) ✓; 4545 > 3529 ✓; 105 answer (3,3,2,3) satisfies 216 = 3+3+210, T-free, c = 2, a = 3 (off U_II), gcd(27,105) = 3 ✓.
* F2: 131 and 241 have N_II answers but none with d even (my replay; = N^(8) zero via WILDCARD Lemma 4.1). ✓
* **F4 row — wording error (required fix):** "Full answers, e.g. 409 and 3361 included." 409 is a (★)- and 𝔊*-zero
  (`data/z58/screens`), but **3361 is in neither list**; it is a numerator-8 (N^(8)) prime zero in 𝔐 (WILDCARD F2). Replace
  3361 by e.g. 577 or 1621 (both < 3529; 577 is a (★) and 𝔊* zero, 1621 a 𝔊* zero), or move 3361 to the F2 row.
  This does not affect the certificate (all odd non-squares are donors).

## 4. Required vs optional fixes

Required:
1. F4 row: 3361 mis-labelled as a (★)/𝔊* zero (see above).

Optional:
2. §0 label: coverage can now read "CERTIFIED (author Python engine + independent Opus C replay of both the 24-triple census
   and the full donor census, `REVIEW_CONV_OPUS.md`)".
3. Scope sentence: the pool excludes fixed integer constants of the synthesis; a scheme whose formula contains, say, a
   literal factor 17 (or any T-prime) is not covered at face value (17 alone frees 11 triples). Cheap to state.
4. Add the observation that the adversary is necessary (with all answers supplied every T-prime appears), which sharpens
   "this is an all-answers test" — the phrase is currently ambiguous between "all q" and "all answers at q".
5. Clarify "Conversely one needs ab | x" (§1).

## 5. Promotion

Scoped promotion as **METHOD-CX, one FRONTIER §6 line**, is warranted after fix 1, e.g.: "(z96, CERTIFIED, `notes/z96/CONV.md`
§2, Opus replay) Multiplicative pooling of the letters of one adversarially chosen N_II answer at every odd non-square q < p,
plus p, fails at p = 3529: all donors avoid T = {17,…,509}, every one of the 24 ordinary triples meets T. Not additive or
new-prime schemes, well-chosen/all answers, or inductions with base above 3529." No STATUS change. Not a barrier on ES, any
large-p induction, or CONV-II itself.

## 6. Not checked

* Priority outside the repository (not searched); within the repo I found no earlier pooling-adversary of this form in
  FRONTIER §6, and the note's own §1 survey of related notes (z58–z95) was spot-checked only for the cited section anchors.
* The §1 assessments of prior notes (z75 CONJS_GEN, z91 AMPLIFY, z93 DIRECT, z94 STANDARD) — not re-audited.
* The "B1–6" sentence in §3 (Assessment) — not audited beyond plausibility.
* Behaviour at other primes / frequency of such failures (none claimed).
* Ordinary (non-N_II) donors at odd squares under some normalisation (outside the note's scope; normalisation ambiguous).

## 7. Replay sources (in /tmp/xr during review; essentials)

Triple census: `for x: e=4x−p (skip e≤0, stop 4x>3p); for y=x..⌊2px/e⌋: den=ey−px>0, z=pxy/den integral, z≥y; verify.`
Donor census A: `for a (3a²≤q+1), d (3a²d≤q+1), c ≤ 2(q+1)/(3ad)+2: f=4acd−1; if f | cq+a: b=(cq+a)/f, keep b≥a; verify.`
Donor census B: `for x ≤ (q+1)/3, k=4x−q>0, a|x, a≤b, ab|x, k|a+b: c=(a+b)/k, d=x/(ab).` Both: 34 562 / 28 567 T-free.

## Supplement — CONV through 21f53e9de (R1a complete)

Scope of supplement: `git diff 82ed3bd87 21f53e9de -- notes/z96/CONV.md scripts/z96_conv.py` = one new §2 paragraph
("Exact boundary at this p") + `boundary()` and its asserts in the script. No other change to the note; the F4 "3361"
wording error (required fix 1 above) is **still present** at 21f53e9de.

**Claim.** If the donor gap k = 4x−q = (a+b)/c is also admitted, the two composite donors 543 and 3105 alone recover an
ES answer at 3529 for every choice of their answers: at 543, (x,k) ∈ {(136,1),(140,17)}; at 3105 the answer is forced,
(2,13,1,30); with r = x/8 (k = 1) or r = k (k = 17), the quadruple (1,B,A,A²r) = (1,13,2,68) solves the p-equation.

**Checks.**
* Author script at 21f53e9de replays (`timeout 90`, `ulimit -v 1000000`, <1 s): `Boundary pairs: 17`, earlier output unchanged.
* `boundary()` completeness: q/4 < x ≤ (q+1)/3 follows from k ≥ 1 and k ≤ a+b ≤ ab+1 ≤ x+1; all a ≤ b with ab | x and
  k | a+b are looped. Correct.
* **Independent replay** (my (a,d,c)↦b enumerator, different parametrisation): q = 543 has exactly 17 answers with a ≤ b,
  16 with (x,k) = (136,1) and one, (7,10,1,2), with (140,17); q = 3105 has exactly one, (2,13,1,30) (matching the census in
  §2 of this report). In both 543-cases r = 17. Target: 4·1·13·2·68 = 7072 = 1+13+2·3529; x = 884, k = 7, 1+13 = 2·7;
  denominators (884, 3529·136, 3529·1768) = (884, 479944, 6239272), which is in the 24-triple list (sole T-hit 17). ✓
* Consistency with §2: the T-free adversary at 543 must take (7,10,1,2) (all x = 136 answers carry 17 in a letter), and
  then 17 enters only through the gap — exactly the "new primes from a+b" escape that §2 already lists as not ruled out.
  So the paragraph correctly marks where the §2 certificate stops, at this p.
* Scope: the paragraph says explicitly the donors were picked after the target split and that this is not a construction
  at general p. Agreed. Minor (optional): the recovery map also uses fixed constants (1, 8, the form A²r) and a case split
  on k; "even without prime factorization" is true but the title "Exact boundary" should be read as "the gap suffices here",
  not as a minimality statement (no claim that fewer/other donors fail). Optional rewording: "Boundary at this p".

**Verdict for the R1a note through 21f53e9de: ACCEPT-WITH-FIXES** — the only required fix is still the F4 "3361" label;
the new paragraph is correct and correctly scoped. Promotion recommendation (§5) unchanged; the FRONTIER §6 line may add
"admitting the donor gap k recovers p = 3529 from donors 543 and 3105 (post hoc)".
