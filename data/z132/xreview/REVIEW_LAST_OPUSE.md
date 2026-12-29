# REVIEW_LAST_OPUSE — cross-lab hostile review of z132 LAST §§8–10 at `036f59453`

Reviewer: Claude Opus (Pi side agent z132-rlaste), reviewing Astra work. I read `git show 036f59453:notes/z132/LAST.md`
and `git diff dd02ffa60..036f59453`. The diff touches only `notes/z132/LAST.md`: it adds the §0 "Result (§§8–10)" line,
one Label sentence and §§8–10. It adds no scripts or data.

**Verdict: ACCEPT-WITH-FIXES.** The mathematics of §§8–10 checks out line by line, and I found no false statement or
gap that affects the theorem. Every fix below is about form, scope or labelling. One of them (F3) is an optional
strengthening that removes a dependency.

**Triage:** BARRIER-SCOPED. Merge it into the same FRONTIER §6 line as LAST §§1–7 ("off-level recycling"). It does not
belong in STATUS. It is no CLAIMED proof, and I found no major flaw.

## 1. Coverage

**Checked by hand, line by line:**
* §8:
  * the parametrisation `x=Gab, kc=b+αh²a, (h,b)=1` from CHARGE §1, and identity (10) for both types;
  * every table entry: the four slots, h, `(G,a,b,c)`, the d-condition `a=(u,x/G)` for rows 2 and 3, directness, `k≡3 mod 4`, and the claim that the third slots are nonintegral;
  * `x₀=Cz−4` and `k₃=z+16(n+2)=Z+64C`;
  * oddness of C, Z and x₀ under (1);
  * `(C,Z)=1`;
  * the "common slot" lemma (11), including both sub-cases and the vanishing case `h²a=16c`.
* §9: all three rows, every congruence, every nonvanishing claim (positivity or parity), every size inequality, and the counting exponents.
* §10:
  * the integral-slot reduction;
  * the third-slot argument, including the three `4p/R` expressions, `RC≡1 mod p` for each row, the `1 mod 4` gap argument and `Y′<p`;
  * the nonvacuity bookkeeping (the `√β` ratio, `z≡3 mod 8`, both factors `>X^β`).

**Replayed numerically:** Python with exact `Fraction`s, all runs in `mktemp -d` scratch, under `ulimit -v 2000000` and a
timeout of at most 90 s each. The scripts are summarised in §5.

**Not checked:**
* §§1–7, except that I re-derived the only input §10 takes from them (the static part of (2) for `pC`; see F3);
* the §§5–6 sieve, beyond the composite-B cost ratio;
* the RAW and REMDESC comparisons (only RAW §§0–1 spot-read for consistency);
* priority;
* any explicit size of the exceptional set.

## 2. Verification of the substance

**(10) and the table.**
* Type II: `1/(pGac)+h²/(pGbc)=(b+h²a)/(pGabc)=k/(px)=4/p−1/x`.
* Type I: `(b+pah²)/(pGabc)` gives the same.

All three rows hold identically:
* Row 1: `zC=x₀+4`.
* Row 2: `Zv=zv+16v`. Here `(4v, zv²)=v`, so `d=a`.
* Row 3: `Z+64C=k₃`. Here `(8C/w, CZ/w²)=C/w²` because Z is odd and `(w,Z)=1`, so `d=a`.

The rows with `v,w>1` give the *same* rational triples, so the merging is legitimate. Row 3 has debts 8w on one vertex,
with minimum 8. The third slots are `p·odd/4`, `p·odd/16` and `p·odd/64`, so all are nonintegral.

**(11), the common slot `Gac=C`.**
* Type I: `b(4Gac−1)=p(c+ah²)`. The deduction `p|n` additionally needs `p∤b`, which holds since `b≤x<p/2` (fix F5).
* Type II: `nb=pc+h²a`. Then `p≡−16 mod n` and `4C≡1 mod n` give the three congruences of (11).

Case `h²a=16c`: since a and c are odd, `v₂(h)=2`. Writing `h=4h′`, the conditions `h′²a=c` and `(h,c)=1` force `h=4`, `a=c`.
Then `b=zv` and `k=z+16`, which is row 2.

Otherwise:
* `max(a,c)≥n/(16+h²)`, so `G·min(a,c)≤(n+1)(16+h²)/(4n)=O(U²)`.
* The relevant dividend is at most `O(U⁶)<n` and must vanish.
  * `Ga²h²=4` with G and a odd gives `G=a=1, h=2`. Then `nb=pC+4`, so `b=x₀` and `k=z`: this is row 1.
  * `64Gc²=h²` with `(h,c)=1` gives `c=1`, `h=8w`, `G=w²`. Then `b=(p+64C)/n=Z` and `k=k₃`: this is row 3.

The lemma holds as stated. It has no exceptional set and uses no range condition on k.

**§9, first row (k=z).** The congruences are correct.
* For II use `p≡−16 mod z` and `Gab≡−4`.
* For I use `b≡−pah²≡16h²a`. Then `4Ga²h²≡−1` and `Gb²≡−64h²`.

Nonvanishing:
* `Ga²h²=4` is row 1.
* `Gb²=4h²` is impossible by parity, which is more direct than the note's `h²|G` remark.
* `b−16h²a≠0` by oddness of b, and the others are positive.

The bound `max(a,b)≥z/(16h²+1)` holds. The count `Σ(X/(Gsz)+1)·U·d(·)` gives `≪X^{1+o(1)}U³/z`, matching
`X^{1−ε+o(1)}U³`.

**§9, second row (k=z+16, x=Cz).**
* The slot refinement exists even when `(C,z)>1`, by distributing the exponents of each prime. The note's "Assign" should say that it exists (F7).
* `p≡−64C mod k`.
* The II test `k|Bz₃+h²Az₂` is correct.
* The I test: `b(1+4Ga²h²)≡b−64Cah²` gives `k|z₃−64γA²h²z₂` after cancelling B, which is a unit.
* Cost of the large branch: the "+1" rounding term needs `z·others≤X/U²`, so the total is `≪X^{1+o(1)}/U`, as claimed.
* "Otherwise" branch:
  * `|D|,|E|≪U⁸`; the dividend is nonzero by positivity in II and by oddness of z₃ in I.
  * Hence `z₁·min(z₂,z₃)=O(U⁸)`, and both identities have size `O(U²⁴)<k`.
  * In I the signs exclude both identities. In II, `Bz₁z₃²=16h²A` is impossible by parity.
  * `h²Az₁z₂²=16B` gives `Ga²h²=γA·16B=16C`. Then `h=4v₀`, `b=av₀²z` and `v₀=1`, which is row 2.

Correct.

**§9, third row (k=Z+64C, x=CZ).**
* The largest factor satisfies `y≥(CZ)^{1/6}`, and `k=Ly+M₀` has positive coefficients in all six positions.
* The resultant step `k|L^{deg F}F(−M₀/L)` is valid without coprimality, as claimed.
* Cost: `X^{5/6+o(1)}U`.

Zero cases:
* II: the four placements of y in a or b give ratios `h²a/b=64C/Z` (y in A or Z₃) or `Z/(64C)` (y in Z₂ or B). I re-derived all four. The latter is impossible by parity, and y in G does not occur.
* From `Ga²h²=64C²`: G is a square, `h=8u`, `wau=C`, `wb=uZ`, `u|w`, and `(w/u)|(C,Z)=1`. This is row 3.
* I: the zero is negative only in degree 1, so y is in G.
  * y=Z₁: parity.
  * y=γ: `4Ga²h²Z=64C`, so `ah²Z²=16b`, so `Z²|b|CZ`, so `Z|C`. This contradicts `(C,Z)=1`.

Exhaustive and correct.

**§10.**
* x-slots (p-units) can only match `x′`, and `pC` can only match `pG′a′c′`. An integral slot in a neighbour's third
  position would make that neighbour an ES triple, which the no-completion statements exclude.
* For the third slot `p/W`, the three `RC≡1 mod p` identities hold. I checked `n≡16/z mod p`:
  * `4C−4/x₀≡1`;
  * `4C−16/z≡1`;
  * `4C−64C/Z≡1`, using `n(z+16)≡16(n+1)`.
* `4p/R` equals:
  * row 1: `p+p/(x₀C−1)`, which is in `(p,p+1)` for n larger than about 16;
  * row 2: `p+16p/(p+z)`, which is in `(p+15,p+16)` for `n>15`;
  * row 3: `p+16n−256/z`, which is in `(p+16n−1,p+16n)` for `z>256`.
* In each case the next multiple of 4 is more than 2 above. So `Rx′−p≥R/2`, `Y′<p/R<p`, `Y′=C`, and x′ is then determined.

Correct. The `o(1)` claims need only the explicit thresholds `n>16` and `z>256`, not `X^ε`. Stating them would help (F7).

**Nonvacuity.**
* `p+16=17qB≡1 mod 8` and `n≡3`, so `z≡3 mod 8`. Both factors exceed `X^β` because B is composite.
* B is `≡3 mod 8` and supported on primes `≡1,3 mod 8`, so it has a prime `≡3 mod 8`.
* Discarding prime B costs `c_H^{−2}β^{−(d−2)}` against `𝒱`'s `β^{−(d−1)+1/2}`, a ratio of `O_H(√β)=O_H(δ)`. This is absorbed by the main term `√δ𝒱` as δ→0.

Correct at the sieve-sketch level inherited from §§5–6.

## 3. Numerical replay (all exact; no counterexample)

| test | coverage | result |
|---|---|---|
| table identities, (10) for every lift found, oddness, `(C,Z)=1`, `n,z≡3 mod 8` | 188 splits (primes `p≤2·10⁶` in Mordell classes with (1), `min(n,z)≥300`), 300 + 60 random splits with n, z prime `≡3 mod 8` | all hold |
| §10 third slot, **with no shape restriction at all** (every integer x′ in `(p/R,p/2]`) | 327 rows (all splits at `p≤2·10⁵` with (1), any n,z) + 180 rows (above) | 0 other triples |
| `pC` has no ES completion (divisor criterion `n\|u+v`, `u,v\|pC`) | 34,655 pairs: all primes `p≡1 mod 4`, `p<4·10⁵`, all `n\|p+16`, `n≡3 mod 8`, `n<p`, **without (1)** | hits only at `n=3` |
| `Gac=C` neighbours, any k, both types, `h≤8` | 188 splits, `n≥300` | none outside the rows |
| §9 exhaustiveness, `h≤8` | random n,z prime in `[10³,3·10³)`: 300 samples; in `[2·10⁴,5·10⁴)`: 60 samples | extra lifts at one of the three rows in 95/300 and 1/60 samples respectively |
| brute-force full component (all direct k<p, both types, `h≤8`) | 6 splits, `p≈8·10⁴–1.2·10⁵` | size 4 when z is the larger factor (one toy extra at row 1 or the pC slot); 41–399 when z is small |

The §9 extras behave as the counting predicts. An extra lift at one level appears with probability about `d₃(x)·h/k`, which
falls from about 30% to about 2% as z grows from `2·10³` to `3·10⁴`. The theorem is purely asymptotic: with `U^{24}<z`
and `ε<.01` it is far beyond any computable scale. Every anomaly found is of the predicted small-modulus kind. No
structured family survives growth in z. `pC` behaves deterministically, as F3 explains.

## 4. Critique and required fixes

**F1 (§0 Result §§8–10, required).** The sentence "A whole component with exactly three rational triples, sharing any
denominator, even the nonintegral one" is opaque. "At almost all primes subject to supplying the indicated large split"
is misleading, because primes with (1) have density zero. Proposed text:

> In the graph whose vertices are the triples (10) of direct lifts (any `k<p`, both types) with reduced root `h≤p^ρ`, joined when they share any denominator, the debt-two launch at `k=z` lies in a component of exactly three triples (`k=z,z+16,z+16(n+2)`). Their exact direct minima are 2, 4 and 8. None of the four integral denominators lies in any ES solution. This holds for all but `O(X^{1−δ})` primes with (1), simultaneously for every split `nz=p+16`, `n,z≡3 mod 4`, `min(n,z)>X^ε`. §10 exhibits `≫X/(log X)^d` such primes.

**F2 (§0 Scope, required).** Add the scope of §§8–10:
* Only shape-(10) triples count, with `h≤p^{ε/100}`.
* Without the cap, the p-unit Type II vertices are all connected by [RAW](../z112/RAW.md) §0. RAW's labels are exactly the Type II triples (10), and its moves, which retain x or Y, are a subset of these edges. The isolation is therefore exactly a **height barrier**: any escape must pass through a triple with `h>p^ρ`, a non-(10) triple, or a move releasing all denominators.
* There is no effective onset. At computable sizes extra lifts are common (§3 above).

**F3 (§10 and Label, recommended).** `pC` does not need the exceptional set of (2). Every ES completion of `pC` is
SMALL §1's static parametrisation, which is §8's Type II at `h=1`. The §8 argument at `h=1` then gives:
* `max(a,c)≥n/17`, so `G·min(a,c)≤4`;
* `|Ga²−4|≤12` and `64Gc²≤1024`, both nonzero by oddness.

So no completion exists once `n>1023`, for **every** prime with `n|p+16`, `n≡3 mod 8`, even without (1). Numerically,
the only hits are at n=3. Citing this makes the component's exceptional set come from §9 alone. Otherwise say
explicitly that §10 uses the static part of (2), that is, §2.

**F4 (§0 Label, required).** The "nonvacuity" uses the §§5–6 sieve, which is at UNLOCK §3's careful-sketch level. Say that
it inherits that label. The component theorem itself is elementary: divisor bound plus SCARCITY §1 and SMALL §1.

**F5 (§8 Type I line, minor).** "imply `p|(4Gac−1)`": add "since `p∤b`, as `b≤x<p`".

**F6 (§8 theorem gloss, minor).** "One may change k at least twice and allow an arbitrary number of further changes
retaining a denominator, even at debts far above eight" overstates. The component is a 3-clique, and any walk merely
cycles. The only "debts above eight" are the `w>1` representations of the row-3 vertex. Proposed text: "any walk along
shared denominators through triples with `h≤p^ρ` stays among these three."

**F7 (§9 and §10, minor).** In §9 row 2, say that a slot refinement *exists* when `(C,z)>1`. In row 1, replace the `h²|G`
remark by the plain parity argument. In §10, state the explicit thresholds `n>16` and `z>256` for the `o(1)` steps.

**F8 (Review and Triage lines).** Update "Review: none" to this review. Mark §§8–10 BARRIER-SCOPED, merged into LAST's
FRONTIER §6 line. STATUS delta stays none.

**Debate point, not a fix.** The value of §§8–10 depends on whether "share a denominator, cap the reduced root" is a move
class anyone would use. It is meaningful as the height-capped counterpart of RAW's unrestricted connectivity. It shows
that cheap local recycling from a debt-two launch dead-ends after two level changes, at primes that are soluble by the
planted §5 payment. It says nothing about non-(10) moves, or about moves through small factors (the note's own **Gap**
paragraph). The note scopes this honestly, apart from F1 and F2.

## 5. Replay scripts (scratch only, summarised)

* `replay.py PMAX H0 MINS THIRDMAX`:
  * a sieve of primes in the Mordell classes with (1);
  * every split `n,z≡3 mod 4`;
  * an exact enumeration of all lifts at the three k (every `G·a·b=x`, `h≤H0`, `(h,b)=1`, both types);
  * `Fraction` assertion of (10);
  * the divisor-criterion ES test on `x₀`, `Cz`, `CZ` and `pC`;
  * all `Gac=C` lifts at any k;
  * the unrestricted third-slot search over x′.
* `large.py`: random primes n, z `≡3 mod 8` with `p=nz−16` prime (then (1) is automatic), running the same row and ES tests.
* `comp.py`: the brute-force graph over all `k<p`, followed by a BFS from the row-1 triple.
* `pc.py`: the `pC` completion test without (1).

Peak memory was well under 1 GB, with a single process each time.
