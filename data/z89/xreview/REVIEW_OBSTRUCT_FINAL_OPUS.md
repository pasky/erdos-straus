# z89 OBSTRUCT final (R2b, §11) — Opus hostile cross-lab audit

**Exact range `ec162be0d..f619ea843`**, a single commit `f619ea843`, read via `git diff`/`git archive`. It changes
`notes/z89/OBSTRUCT.md` (§0 and the new §11) and adds `scripts/z89_obstruct_projection.py`. No master file is touched.
Earlier reports: `REVIEW_OBSTRUCT_OPUS.md` (§§1–8) and `REVIEW_OBSTRUCT_R2_OPUS.md` (§§9–10). Reviewer: Claude Opus
(author lane: Astra). No descendants.

**Verdict: ACCEPT as labelled; no required mathematical correction.**
* **Type II capture** is PROVED relative to `notes/z84/GEOM_LATTICE.md` Thm 1 (the Elsholtz–Tao parametrisation, which
  the repository proves) and reciprocity.
* **The Type I tail restrictions** are PROVED. All four bullets hold, and I checked them on every invisible triple found
  by exhaustive enumeration.
* **The 200041 example** is correct, and its triple is the unique invisible one at that prime.

Triage NULL is appropriate. The result reformulates what a simultaneous all-seed miss would force; it does not force a
triple. **No STATUS promotion and no ES advance.** There is nothing at CLAIMED level. At most it merits a FRONTIER §6
one-liner at export: "all-seed canonical miss ⇒ every solution is an invisible Type I with 4x−p>2√(pd) and the §11
prime-factor restrictions".

## Required (bookkeeping only)
* §0 Review line: add this report. It currently says "§11 not reviewed".

## Optional
* **Replay description.** The replay paragraph says the script checks "the claimed divisor gaps". It only checks the two
  visibility windows of bullet 1, not the bullet 4 gap or the ρ bounds. Either reword, or add those checks; I did them
  independently, see below.
* **Bullet 4 ("a true divisor gap").** Add the one-line reason the interval is never empty:
  ρ²/(4ed) ≤ ρ/(4d) < 2ρd, since ρ ≤ e.
* **Disproof paragraph.** "The two divisor gaps" is ambiguous. Name them: the windows (k/4,p) and (H/4,p) on X_k and
  Y_H, and the bullet 4 gap on t.
* **§0 Label.** Add "rel. `GEOM_LATTICE` Thms 1, 3(b)" for §11.
* **Scope.** The §11 proofs use only p≡1 (4). I also replayed them at 207 primes p≡1 (4), p≢1 (24), p<4000, with no
  failure (2 invisible triples). The stated p≡1 (24) scope is safe but narrower than the proof needs.
* **Smaller examples.** Invisible triples are not rare at small p. 1033 has
  (e,b,t,d)=(11,13,121,2), triple (286,2662,17873999), which exercises d>1. 200041 is presumably chosen to lie in the
  hard class 121 mod 840; the note claims no minimality, so this is fine.

## Hand verification

**Visibility principle: PASS.**
* R|X_j with R<p and 4R>j makes j the least positive representative of −p mod 4R, so j is canonical; the converse is
  immediate.
* For Y: R|Y_j gives j≡−1/p (4R), and E=Y_j/R<p, so Y_H=Y_j.
* Every two-term split of a reduced a/L comes from (ay−L)(az−L)=L² with D₁≡−L (a). Then D₁/L=u/v in lowest terms has
  u,v|L and u≡−v (a), so the §1 decoder reproduces the split.
* Visibility therefore reduces to one of the triple's denominators lying in {X_k, pC_k, pY_H} over negative seeds.
  This is exactly what the lane script tests by brute force.

**Type II: PASS.**
* From GEOM Thm 1(II): x=ebt, the other two are multiples of p, so x is the smallest denominator and x≤3p/4.
* The transfer χ(u)=(u/j) holds on divisors of X_j and Y_j. The §1 argument works for odd primes; for Y use pj≡−1;
  at 2, pj≡−1 (8) gives j≡−p (8).
* (bt/j)=(−t²/j)=−1. The case split t / et / x always gives a negative R≤x<p with R≥t≥j/2, so 4R>j.

**Type I: PASS.** Each step was checked by hand.
* **Visibility forces the signs.** χ(e)=−1 by GEOM Thm 3(b), and χ(bt)=−1 on Y_H. Suppose b is positive. If k<4eb the
  seed eb captures the triple. Otherwise H≤b, so t<p and 4t>H, and the seed t captures it via Y. A negative d makes x
  itself a seed.
* **ρ bounds.** k>4Ld because k is odd. et and bt exceed p, so H>4e and H>4b. x/ρ and ρt are negative; with 4eb>ρ this
  gives k>4ebd/ρ and H>4eb/ρ. Both bounds are integers because ρ|eb. Then kH=4eb²+1 gives ρ²>4ed.
* **Consequences.** e,b≥ρ, so ρ>4d. e has a single negative prime, with a positive cofactor <ρ/(4d). k<eb follows from
  H>4b, together with k=eb ⇒ eb|1. If d had a negative prime f, x/f≥eb>k/4 would be visible. Also 4Ld≥4√(xd)>2√(pd),
  b³>4ebd=p+k and 16d³<x.
* **Bullet 4.** For u≤2ρd, ρt/u≥t/(2d)≥H/4, with no equality since H is odd. It is a negative divisor of Y_H, so
  ρt/u≥p+1. That gives pρH≥4ebup+4eb−ρ, hence H>4ebu/ρ (an integer bound), and so ρ²>4edu.
* **Disproof test.** It is necessary for an invisible triple. It is sufficient for a solution, because t=dH−b gives
  4ebt=pH+1.

**200041 boundary reasoning: PASS.** 200041≡121 (840), and the triple sums to 4/200041 exactly.
* x=51049 has only the negative divisors 71 and 719, both <k/4.
* The negative divisors of ebt below p are ≤5752<H/4=8833.75; the next one is 307217>p.
* y=2457736>p cannot be a canonical X_k: X_k=mR<p by §10. It cannot be a C or Y first denominator either, since those
  are multiples of p.
* z as a C first denominator would need k=pH, but canonical k<4p is ≡3 (4) and coprime to p.
* x is not a multiple of p, so it cannot be a C or Y first denominator.
* Seed 23 gives X_k=50025. Seed 11 gives pRE=310127163038, the Type I triple via Y.
* The bullet 4 gap holds: the positive divisors of t=2³·4327 are 1,2,4,8 (<17.75) and multiples of 4327 (>142).

## Independent replay
I wrote my own code (`/tmp/rvf/rvp.py`, not committed). It brute-forces **all** ES triples (all x∈(p/4,3p/4] and all
splits via D₁D₂=L²), checks each with `Fraction`, and determines visibility from the canonical seed set (k and H
computed two ways). For every invisible triple it recovers (e,b,t,d) via g=gcd(x,y) and asserts every §11 claim:
* the two windows;
* the four signs;
* k·ρ>4ebd, Hρ>4eb, ρ²>4ed, 4d<ρ≤min(e,b), k<eb;
* exactly one negative prime in e, and no negative prime in d;
* k²>4pd, b³>p+k, 16d³<x;
* the bullet 4 gap for every positive u|t.

Coverage:
* **All 385 primes p≡1 (24) below 30000:** 22,071 triples. Every Type II triple is visible. Eleven invisible Type I
  triples (at 1033, 11113, 16249, 18289, 19609, 21313, 23209, 23761 and others) satisfy every assertion.
* **207 further primes p≡1 (4) below 4000:** all assertions hold.
* **p=200041 in full:** 82 triples, exactly one invisible, namely the stated one. All assertions hold.

The lane script replays in 0.4 s and matches.

## Not checked
* External priority (the note disclaims it).
* Whether the all-seed miss hypothesis can occur at any prime: no such search was asked for or done.
* Lean.
* Master-file consistency (no master edit in this range).
