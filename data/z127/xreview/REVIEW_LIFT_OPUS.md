# Hostile cross-model review — z127 LIFT (Opus 5.5 on Astra)

Target: `ef519cb0d:notes/z127/LIFT.md` (the whole diff `446540a69..ef519cb0d` is this one note: there are no lane
scripts or data). Reviewer: Claude Opus 5.5, independent of the author's lab.

**Verdict: ACCEPT-WITH-FIXES.** Triage **NULL** agreed. STATUS delta `none` agreed. I found no mathematical error in
§§1–5. The fixes below are about scope wording, labels and readability, and do not change any theorem. There is **no
CLAIMED proof** of ES or of any listed relaxation. The note itself says so, correctly.

## 1. What I checked and how

All of this is independent of the author's code. Scratch is in `/tmp/liftrev.e3tmJk/` (not committed, per the task),
using uv, `ulimit -v ≤ 3 GB`, one process, and every run under 25 s. The engine is my own: TILT (1) and (2), with the
negative continuant of the doubled entries, the full rectangle, and positivity and unit checks on every entry.

| claim | how | coverage | result |
|---|---|---|---|
| §1 definitions: `N` (two forms), `y=E₃₁=4sN−pB`, `D=us−wb`, label `2m=E₃₂`, `x=E₂₂=4bt−Q`, `2L=E₁₄`, `P=E₀₄=K(u,v,w,l)`, `bN−uvy=D`, `y(x−1)/4=bm+D`, `y(P−1)/4=NL+D`, `C=K(v,w,l)/2`, `ly−b=sP−pC`, `4NC=PB+1`, and `st=vw+Cm` given `P=1+4tL` | sympy, symbolic | all identities | all true |
| §1 exchange (2), forward direction: (3,2) terminal ⇒ `x=1` or (1,4) terminal with `mL=D`, `P=1+4tL`, `pt=N+mP`, positive unit rectangle, `m,L<p/4` | brute force over all (3,2) prefixes with `N≤3p`, `0<y<3p`, `0<m<p`, at primes `p≡1 (4)`, `p<700` | 19,947 terminal lists: 13,942 have `x=1`, 6,005 exchange | 0 failures |
| §1 exchange, reverse direction: (1,4) terminal ⇒ (3,2) terminal unless `m=0` | brute force, `p<500` | 3,371 terminal (1,4) lists | 0 failures, and `m=0` never occurs |
| §1 (3): every factorisation `mL=D` with `m≡−N (y)` gives two positive, unit, terminal refits | the same sweep, all divisors of D | every prefix with `0<y<p` | 0 failures |
| §1 "for `0<y<p` the four powers automatically give a unit rectangle" | an exhaustive enumeration `0<e,b,y<p` over `(u,s)→v→w` | 135,305 prefixes, `p<700` | all positive and unit |
| §1 sign `(p/P)=−1` | Jacobi symbol on every exchange with `m,L>0` | 1,471 exchanges, `p<300` | all −1 |
| §2 (4)–(5): the six identities, both charge equivalences, payment iff `Δ|X_j²`, the triple is Type I | numerical, at every prefix with `y|s` | 469 prefixes, `p<400` | 0 failures |
| §2.1 (5a): an exact classification of which `(row,y)` realise a given oriented Type I triple | exhaustive four-power enumeration against an **independent** enumeration of all oriented triples `(X,n)` with `X≤X_max` | 893 oriented triples, `p<700` | predicted set = actual set every time |
| §2.1 example at `p=173` | by hand | | correct (`y=5`, `D=42`, `(50,325,22490)`, `a=5`, `r=2`, normalised `(1,2,2;50)`, `t=3`, `l=5`, `L=21`) |
| §3 (6): every (3,2) refit of the rigid state `(4;x,y,4)` with `y|s` | brute force over all (3,2) arms with `b=m=2` and the given y, compared with the parametrisation (6) | all `p≡1 (24)`, `p<80,000`, every split `y≡5 (8)`: 978 (p,y) cases, 410 refits | sets equal; every brute arm has state `(4;x,y,4)` and a positive unit rectangle |
| §3 (7)–(8): the second-charge list equals the (6)-refits with `h≥1` and `v|2N`; the triples (8) are valid | the same sweep | 9 second-charge refits (`p=5689, 13249, 20809, 31873, …`) | sets equal; all triples valid |
| §3 "genuinely different" proof (`a=2`; `r=v` or `H`; `4v,4H∤n+1`; CORE (11), MIN §9 canonical, MIN (14) noncanonical) | line by line against CORE §7 (11)–(13) and MIN §§9–10 | — | correct |
| §2 dictionary to OBSTRUCT (9) | all eight relations of OBSTRUCT (9) substituted | — | correct |
| §4 constants | `p₀=4648009+M/5`, `p₀≡289 (840)`, `gcd(p₀,M)=1`, the four forms are units at M (`gcd=1`), `37∤p₀+291`, `4·3107|p₀+63`, `3|s₀+a₀`, `3107=13·239`, `989=23·43`, `gcd(17·989,5M·11·41·283)=1` | — | all true |
| §4 example `p=4648009`, `v=17` | engine | — | p is prime; refit `(235,17,37;4945,118198)` has state `(4;929605,5,4)`, `e=291`, `n=503`, `H=989`, the first charge fails, and the triple `(1181976,68763192,2716701449920188)` is valid. A arm `(1,…,148;1162003,1036)`: state `(2;21,221405,748)`, with `221405=592·374−3`. Type II split at `X₆₃` verified. The A—D straight join selectors hold. |
| §4 construction with J=3 | chose `v₁=17` and two more v by the recursive coprimality rule, solved (9) by CRT (78-digit modulus), took the first prime in the progression (80 digits, `≡289 (840)`) | — | all three refits exist, have state `(4;(p+16)/5,5,4)` with positive unit rectangles and `e=291`, fail `w|u²H`, and pay distinct triples with three distinct n. The A arm is valid, and so is the Type II split. |
| §4 Dickson admissibility | by hand at the v primes (5,9,13,21) and the H primes (−291,−287,−283,−275; 97∤H since `5H≡−2 mod 97`); mechanically at M | — | admissible |
| §5 replay script | ran it verbatim | — | passes |
| §5 K4-label claim | **independent exact test**: for `j=299, 171695` I enumerated every `U,V` with `4UV=j+1` and every divisor of `X_j` and `Y_j`, and solved for actual K4 words in the outer position (which covers `4WT−1` by reversal) and the inner position. Sympy identities `X_j=T(Wj−U)` and `(pj+1)/4=(jT−V)(jU−W)`. Sanity check: the same code recovers 30/30 planted outer K4 labels. | — | no K4 word has either label. `200545103>p` is excluded by size. |

**Hand audit:**
* all of §1;
* §2 including the equivalences;
* §2.1 in both directions, including positivity: `b=(y+e)/(4w)>0` and `j>0`, since a nonmultiple always exceeds p/4;
* §3 (6), (7) and the distinction proof;
* §4's compatibility, coprimality, the failure of the first charge, and the exact-cost argument: with `p+4` prime, no
  red A—A, so the middle half-sum is at least 3.

## 2. Was it projected or conditional, and what was paid?

* **Terminal exchange (§1):** this is an actual algebraic pairing of formal depth-five prefixes. It is not a replacement
  on the same return, and the note says so. The bound `m<p/4` without Type II is PROVED. My data refine it: a terminal
  (3,2) list with `x=1` occurs **only** when `y>p`, that is, when `D<0`. When `0<y<p`, the alternative `x=1` and the
  exception `m=0` are both vacuous.
* **Payments (§2):** both rows are actual Type I triples whenever (5) holds, and they are p-units. Nothing is assumed
  beyond `0<y<p` and `y|s`.
* **Projection (5a):** this classifies supplied triples. It is not a supply. The note says this repeatedly, correctly.
  The normalisation to `w=r|D` and the `T_r` refit are correct. The claim that one of the pair "occurs on an actual
  return" rests on CONTROL §3, which I did not audit.
* **§3:** the D-arm parametrisation and the second-charge search are exact on the given rigid state. Existence of a
  suitable v or H is **not** shown; §6 states this gap honestly.
* **§4:** unconditional (with Dirichlet) for "J paid refits on one rigid state". It is CONDITIONAL on Dickson only for
  the prime-values clause and the exact-cost clause.
* **Hard-prime relevance: none.** Every prime of (9) has a Type II split, since `13·239|X₆₃`, and §5's prime has one
  via `71|p+8`. The body says so in both places; §0 says it only obliquely (see F1).

## 3. Required fixes

* **F1 (§0, Scope/Result).** Say explicitly that every prime of §4's progression, and §5's example, has a Type II
  solution, so its global odd minimum is one. "Arbitrarily many releases on one rigid diagonal" therefore concerns
  non-hard primes, and the "exact winding three" statements are not evidence about a hypothetical global three.
  Present wording: "not global odd minimum three". It is accurate, but a reader of only §0 could miss that the minimum is
  in fact **one**.
* **F2 (§0, Label).** §5 is an exact finite computation, now independently replayed (§1 above, an exact K4 solve rather
  than the necessary-condition test). Relabel it CERTIFIED: a single author engine plus an independent Opus replay. Or
  keep EVIDENCE, but then do not quote the §5 claim as a fact elsewhere.
* **F3 (§1, Exchange).** Add one sentence:
  * for unit prefixes `m=0` is impossible (`D=0⇔y=p`);
  * `x=1` happens exactly when `D<0`, that is, `y>p`.

  Also, before "the remaining shape (5,0)", state that the normalised depth-five shapes are `(1,4),(3,2),(5,0)`, and
  that the first two meet at the common `(3,1)/(1,3)` cut. That is what makes "every terminal occurrence at depth five"
  exhaustive.
* **F4 (§4, Dickson clause).** Say why `(p+8)/3` is required to be prime, or drop it. The exact-cost argument as written
  uses only `p+4` (no red A—A) and `(p+16)/5` (a unique rigid split).
* **F5 (notation, global).** Add a one-line local-notation list. The following collisions remain:
  * `d` (the §2.1 gcd factor) versus `d=3107` (§4);
  * `a,r` (§2.1) versus TILT's state label `a` and the K4 power `r₀`;
  * `M` (the modulus) versus `M_m` (the mate);
  * `Z` in (7) versus the "third denominator";
  * `x,y` both as neighbours and as factors of `p+16`. These coincide in §3, which is consistent, but the note should
    say so.
* **F6 (§5 script).** Add `assert 200545103 > p`, matching the size exclusion in the text. Note in the text that the
  script tests a necessary condition, using all divisors.
* **F7 (§3, "in either orientation").** Clarify that this means "whichever nonmultiple of (8) plays the test's
  designated X". The proof does exactly this.

Optional (not required): §0's Result could name the integer `D=(p−y)/4` explicitly as "the same integer" controlling
both charges (`w|uD`, `v|bD`).

## 4. Critique and challenge

* **Is the "outside CORE (11)/MIN §9" result worth anything?** It is a correct, sharply scoped distinction between ways of
  reaching one triple. It is not a new kind of supply, because the second charge (`v|D`, `H|Z`) is again a divisor
  hit in a congruence class on actual integers: the B2 shape. NULL is right. I would not promote it to FRONTIER §6
  unless the orchestrator wants a METHOD-CX line saying that "CORE (11) and MIN §9 do not exhaust the payments on the
  D arm". It does not rule out a method.
* **Falsifiers.**
  * F1 and F2: handled correctly. The odd input needs the sheet character, and no even multiplier is claimed.
  * F3: prime-only use is correct.
  * F4: §4 and §5 sit at Type II primes, and the note concedes this. All the §4 positive content is therefore vacuous
    for ES itself.
* **Where it could have failed, and did not:**
  1. Exhaustiveness of (3) and (5a), including converse positivity. Both match brute force exactly.
  2. The (1,4)⇒(3,2) direction needs `m≥0` from `st=vw+Cm` with `C>vw`. I checked `C>vw` for `l≥1` by hand.
  3. §3 needs v odd. This follows from `D` being odd at `p≡1 (24)`, `y≡5 (8)`, which the note uses implicitly via "v
     is odd". Worth one explicit clause.
  4. §4 needs `37∤u`. It is correct via `p₀+291≡27 (37)`.

## 5. Not checked

* CONTROL §3 activation (the "occurs on an actual prime return");
* the EISEN dictionary (winding one ⇔ Type II, sheet character);
* the TILT §1 closure, realisation and no-wrap;
* the STARS (10)–(11) derivation of the A arm (only its numeric state, at three primes);
* any Dickson-conditional prime (none exists to test; only admissibility was checked);
* priority and literature;
* no Lean.

Brute-force coverage is the stated small-p boxes only. The §1 forward sweep bounds `N≤3p`, `y<3p` and `m<p`; the
exhaustive `0<e,b,y<p` enumeration covers the `0<y<p` claims fully at `p<700`.
