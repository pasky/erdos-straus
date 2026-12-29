# Cross-model hostile review — z126 UNROLL (Opus 5.5 reviewer, Astra author)

Reviewed: `notes/z126/UNROLL.md` and `scripts/z126_unroll.py` at `dd5873b88` (diff `c284767f2..dd5873b88`: these two files only, no data).
Read alongside: CORNERS §4 (z125), OFFAXIS §§1,6 (z124), all at `dd5873b88`.

**Verdict: ACCEPT-WITH-FIXES.** Every finite claim of §§3–6 that I tested replays exactly, through the author script and through an independent
reimplementation. The proofs in §§1, 2 and 5 check line by line. There is no CLAIMED proof of ES and no major flaw. The fixes concern scope and framing:
the two "positive transfer" stories (§4, §6) are weaker than §0 suggests (F1, F2), and §0 overstates §5 (F3).

**Triage:** I agree with METHOD-CX / BARRIER-SCOPED. The §3 cut gives one FRONTIER §6 line, merged with the CORNERS §4 line (same root cause:
retention-closed moves at 753001). §5 is a small PROVED tool. §§4, 6 are DATA/examples. STATUS delta: none (agree).

## 1. What I replayed (coverage)

All runs used `uv run --offline --no-project`, a `ulimit -v` cap, `timeout`, one process and a `mktemp -d` scratch directory.

1. **Author script**, unchanged (`ulimit -v 680000`): exit 0, 37.6 s, max RSS 36 MB. Its output matches the note: 1330 walks; the splits in the table;
   X-lists below 2p² of sizes 3, 3, 2 and 18; last separating moduli 421 and 475; `X_{−8}` divisible by 38; 2521 has 9 obstructed pairs; the
   20521 adjacencies hold.
2. **Independent reimplementation** (reviewer code; appendix A), p=753001.
   * **Walk enumeration.** For every `p/4<X<p` I generated all coprime unordered `(a,b)` with `ab|4X²`, by distributing each prime power, with a
     `≤` ordering rather than the author's 2-power convention. I kept those with `F|a+b` and `b≤2hX`. Result: **1330** walks, all keys distinct,
     no N divisible by p, and the four table rows with identical `(a,b,h)`.
   * **Cut.** For each inside/outside pair I checked: N distinct; the mod-p sets of the six ordered slot ratios disjoint; and the comparisons
     X:X, X:S, S:X, S:S and `S/N=S′/N′`, each separated by some `m≤421` for the three-walk component and `m≤475` for the N=2 walk. These are
     the same maxima as the author's.
   * **Positive control.** X:X between walks 2 and 3 (shared X=188870) is never separated for `m≤300`. This is expected and shows the residue
     test is not vacuous.
   * **No-payment.** I listed all terms below `2p²` (3/3/2/18 terms; the lists agree). At each term I tested (5) directly by divisor
     enumeration (`F|4d+1`, d|X²; or `F|u+v`, (u,v)=1, uv|X). No term pays. This independent check uses (5) rather than the author's (4)
     interpretations.
   * **(5) positive control.** At `M=188252` (F=7), (5) finds `(u,v)=(1,76),(1,2477)` and `4d+1` with d=19, as expected.
3. **Lifting at 19 (walk 3).** The zero-pair classes are 11 mod 20 (=−9), 191 mod 380 and 2091 mod 7220. That is one class at each level for
   19, 19² and 19³, as the "other primes" proposition predicts with d=20, t=1.
4. **p=2521, by brute force** over `x≤y≤z` with no divisor theory: exactly **9** solutions.
   * Primitive AB of each: 3·7·47, 2·3·53, 2·163, 2·29, 2²·7·23, 29, 3·7·53, 7·13·17 and 3³·43. Each contains one of 7, 29, 43, 53, 163.
   * Primes below 400 dividing some term of the N=1862 walk: {2, 3, 5, 17, 19, 23, 41, 47, 59, …}. 7, 29, 43, 53 and 163 are absent. Confirmed.
   * The alternative split `(17,361)` at X=646 gives N=9792, `X_{−1}=588506` and `X_{−2}=23024739718=2·17·29·911·25633`, as stated. Both
     (8)-payments with 29 are actual solutions in my list: `(652,18908,23833534)` and `(638,55462,804199)`.
5. **p=20521.**
   * The packet `K=22,h=839,r=9,x=26` (y=7525) satisfies `4Kxy=ph+r²`.
   * `N−1=3·7·29·59·431`.
   * Zero-pair classes: 13 mod 29, 477 mod 29² and 16456 mod 29³; 10 mod 59, 2665 mod 59² and 114057 mod 59³. One class at each level, as the
     Lemma says.
   * At (187,188) all four valuations are 1, and `(29·59)²|X_187+X_188`, as the Lemma predicts.
   * The Type II triple with g=3, A,B=29,59 checks by hand.
6. **V³ identity.** `V³=4(N−1)V(I+V)` holds exactly for the 3×3 affine L at five random (N,p).
7. **Hand checks:**
   * the I/II identities (4) and the reflection algebra;
   * the inverse embedding, including both neighbour formulas against the 753001 table: `143·679933=97230419`, and the T-neighbour
     `22792420244`;
   * walk 3's split (`2040200=2³5²101²`, J=4114);
   * the N=2 launch (`u=649,w=999,v=299`, `2u²−v²=p`);
   * the §4 numbers (e=7, M=76·2477, 11·2477·77=2098019);
   * the (8) identities;
   * the 2521 packet.

**Not checked:** OFFAXIS's own theorems (§§2–4), beyond the §1 and (7) facts that UNROLL uses. External priority. Any prime other than 753001, 2521
and 20521. My walk enumeration uses the same mathematical reduction (the minimum condition, §2) as the author. The replay is an independent
implementation, not an independent method.

## 2. Line-by-line on the deductions

* **§1 (2).** Correct. `(F,4X²)=1` from `p∤X`. ab | 4X² because `(ab,a+b)=1`. The "(h,ab)=1" is not actually needed.
* **§1, N nonsquare.** Correct: ab square ⇒ a and b squares ⇒ −1 is a QR mod F, which contradicts F≡3 (4).
* **Reflections.** The neighbour is `X′=X(ph+b)/a`, using `4Xh=ph+a+b`. `a′` is integral, `(a′,b)=1`, J and N are invariant, and `F′h=a′+b`
  verifies. (3) is correct.
* **(5) completeness.** Correct. Negative factor pairs are impossible, the second residual is automatic once F | pX+D, and the claim needs no
  minimality of X. The converse constructions with a=1,b=4d (the T-option of I) and a=u,b=v (II) verify.
* **OFFAXIS (7) ⇔ (5).** I checked the valuation-range argument prime by prime, including primes shared by K and n: the range is exactly
  `[−v_l(X),v_l(X)]`. Together with `px/(nr)≡−r²` this gives the equivalence. Correct.
* **N=2 launch.** Correct: Z[√2] is norm-Euclidean, 2 is a QR, the unit of norm −1 exists, u and v are odd mod 8, `w>0`, `a+b=F` and
  `p∤X`.
* **§2.**
  * The bound `W<2p²` is correct (in fact `W≤(M²+pM)≤21p²/16`).
  * `X_0≤Np/(2N−2)`, `X_0≥c(1+1/√N)` and the growth bound (6) are all correct.
  * As the note says, this alone bounds direct tests but not re-entry.
* **§3, closure.** The four slot comparisons, S/N, N and the mod-p ratio invariant (`X_{i−1}X_{i+1}≡X_i²`, all slots p-units because p∤N)
  together cover every retained quantity listed.
  * **Cross-interpretation equalities.** Z_I/p ≡ 1/4, and II/p ≢ 1/4 because the neighbours are p-units. Z_I has v_p=1, so it never equals
    an X.
  * **"Every inventory at every term"** follows from §2 plus (5) plus X-closure. Any split realising (5) at a term X lies on a walk through
    X, hence in the component, and is tested there.
  * **Strengthening walk 3's "not inverse".** The squarefree parts of a and b are invariant along a walk (`a′=(ph+b)²/a`). Walk 3 has
    sqfree(a)=2 and sqfree(b)=17, so it is **never** of inverse shape at any vertex, not just "at this split" (F5).
* **§4.** The arithmetic is correct. The framing is the problem (F2).
* **§5 Lemma.**
  * Mod q, Δ drops by p and `Δ²+pS≡0` holds, so there is a unique first-level class.
  * In `L^q`, every term from degree 3 on is divisible by q² for q≥5, which gives `L^{q^k}≡I+q^k(V−V²/2)`.
  * `W e₃` has first coordinate Np/2. The second zero follows from `S(S+pN)=4NX_iX_{i+1}`.
  * Exact-valuation avoidance, the inverse-side allocation via `{S,T}={Jhr², Jh·4Kx²}` with (r,Kx)=1, and the both-zero case all check.
  * Correct.
* **§5, other primes.**
  * Cyclicity: `det(v,Av)=4(N−1)c²`.
  * d divides q∓1.
  * The centralizer step `B≡α(A−(2N−1)I)`, from trace zero, and the unit first coordinate `2α(N−1)c`.
  * The class moduli `d·q^{max(0,k−t)}`.
  * Correct, and confirmed numerically at 19 (item 3 above).
* **§6 (8).** The identities and the p∤g,t remark are correct. The 2521 obstruction is correct **as scoped**, but see F1.

## 3. Required fixes

**F1 (substance; §0 sentence 4 and §6).** The 2521 "unlimited pooling" obstruction depends on taking the alphabet from **X-terms only**. The slots
`S=Jhb` and `T=Jha` on the same walk all contain `h=7`, and N=2·7²·19 does too. Add 7 to the X-alphabet and two of the nine triples become
supported on it:
* `(644,30252,1217643)`, Type II, AB=2²·7·23;
* `(636,69748,131876031)`, Type I, AB=3·7·47.

§3 treats S and T as first-class slots, so a "slot alphabet" is the natural one, and on it the obstruction is false. §6 does say "not an alphabet
also containing h, N or the moduli F". §0, however, states the obstruction unqualified ("even pooling the original factors … cannot supply"). Fix:
* in §0 write "pooling the prime factors of the **X-terms** (not of the S,T slots, h or N)";
* in §6 state explicitly that adding h=7 alone pays both types.

This makes the counterexample fragile: one label factor dissolves it.

**F2 (framing; §0 sentences 2–3 and §4).** At 753001 the **old** factor 11 already escapes, by the same transfer rule (8): `3p+1=4·11·51341`,
(A,B)=(1,11), e=3, giving `(205364, 2259004, 564751p)`. 11=K divides every term of both original walks. §4's last paragraph concedes this, but
§0 presents the fresh factor 19 from walk 3 as the way out of the cut. Moreover, the walk supplies only the *name* 19. The payment at
`M=(p+7)/4` is the plain ET congruence modulo 4·19 and uses no term of any walk. The divisibility `76|X_0X_{−8}` plays no role in it. Fix:
* state in §0 that the cut excludes **retention** moves only, and that factor extraction already escapes it with an original factor (11);
* demote the "fresh factor" route to an illustration;
* replace "mentioned by the director" with the explicit triple above;
* drop or justify the comparison "direct trace 2098019 < 15603291". No significance is stated for it.

**F3 (§0 last sentence, §5).** "§5 supplies simultaneous prime-power factors on arbitrary walks" overstates the section. Scope it: unconditionally
only for primes q≥5 dividing N−1 (none at N=2); for other q, exactly when a zero pair mod q exists, with arbitrary powers only when the valuation
there reaches t. Also say that co-locating 29 and 59 at X_129 does not pay *at* X_129; the payment is at the unrelated denominator 3·29·59.

**F4 (labels; §0).** The finite certificates in §§3, 4 and 6 have now been replayed by an independent implementation (this review §1), so they can
be labelled **CERTIFIED** (author Python plus reviewer Python, same reduction via (5) and the modular cut, different code). Update the Review line
to cite this file.

**F5 (§3).** Replace "not of the inverse shape at this split (17 is not square)" with the whole-walk statement: squarefree parts of a and b are
walk invariants, sqfree(a)=2 and sqfree(b)=17, so the walk is never inverse.

**F6 (form, optional but recommended).**
* Define "mark" and "inventory" once in §1 (inventory = `Kx², Kn²r²` at an inverse term).
* Delete sentences with no checkable content: "The q=19 escape below needs this change or some other input"; "Neither fact requires the authority
  to reuse a prime more times than it occurs".
* Give a reason for the cutoff "least new prime q>7", or drop it.

## 4. Falsifier and screen comments

* **F1 (odd squares).** Correct: for odd l|X, (l/F)=+1, and also for l=2 when X is even, so neither (5) branch can hold at a unit window.
* **F3.** Primality is used at the right places: the p-unit split, `p∤X` on reflections and the N=2 norm.
* **What the note shows.** It does not show anything about ES at 753001 or 2521; both are paid, and the note says so. As a method result, §3 is a
  clean finite counterexample to "retention-closed re-entry" at 753001.
* **What this review shows.** F1 and F2 together show that the factor-extraction counterpart has no finite obstruction at either example prime
  once natural alphabets are used (S,T slots at 2521; the original 11 at 753001). The "Remaining gap" paragraph is appropriately non-committal.

## Appendix A — reviewer replay sketch (scratch only, not committed as files)

* `mine.py` (124 s, mostly the enumeration):
  * builds a smallest-prime-factor sieve below p;
  * for each X, distributes every prime power of 4X² to a or b and keeps a≤b, F|a+b and b≤2hX;
  * the key is (X, min(S,T)−X, N);
  * the cut uses pending (pair, comparison) sets over m=2,3,… with full residue cycles of (3), plus the mod-p ratio sets and distinct N;
  * no-payment applies (5) by divisor enumeration at every term below 2p².
* `small.py`:
  * 2521 by brute force over x and y;
  * walk alphabet as the primes q<400 with 0 among the X residues;
  * zero-pair classes mod q^k for 29 and 59 at 20521;
  * valuations at 187 and 188;
  * a numeric V³ identity check.
* `ctrl.py`: the X:X positive control and the 19^k class lifting.
