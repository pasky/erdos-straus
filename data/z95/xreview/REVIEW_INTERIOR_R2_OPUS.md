# Cross-lab hostile review (Opus), final R2a supplement: z95 INTERIOR, range 6ef10006f..5aa7ea335

Reviewed: commit `5aa7ea335`, which changes §0, the labels in §§8–9, the p∤C sentence in §9, and adds the new §10
(simultaneous floor-map test, recorded as a failed attempt). I also re-read the §0 labels against §§1–10 as a whole, and
read `LOWERTAIL_ROUND2_FABLE.md` §1.1 (Thm 1, five slots), which §10 cites.

No ES claim is made, so there is no ALERT. I made no changes to the note.

## Verdict summary

| item | verdict |
|---|---|
| R1c/F1 correction in §9 | correct and complete |
| §8–9 label upgrades to CERTIFIED, and the Review line | correct (they match R1c §§3, 5) |
| §10 floor-pair lemma: the floors solve the system; ≤2 fixed pairs, differing by (1,1); the larger one exact; the converse | correct; PROVED (elementary) |
| §10 exactness ⇔ word p=tXY−X−Y, with labels a=tY−1, b=tX−1 and ab≡1 mod p | correct, with one harmless boundary exception (N2) |
| §10 sign comparison: the strict inequality ⇔ a negative extra pair, and that pays by FABLE Thm 1 | correct for p≡1 mod 8; the hypothesis should be stated at the display (N1) |
| §10 "same excess for tr(K(χ)²)"; difference-matrix description | correct |
| §10 "no mechanism forcing strictness, no new claim" | accurate; it can be sharpened (N3) |
| §0 Triage NULL, STATUS none | agree |

**No mathematical errors. No required fixes.** The narrowings below are wording suggestions only.

## 1. R1c/F1 correction

The note now says that on **every** negative crossing p∤C, "otherwise F≡−1 mod p, a square at hard p". It retains p∤C,
hence p∤n=Ca (a is a p-unit), hence p∤h for every h|n².

* This is exactly the amended F1. It uses p≡1 mod 4.
* It covers the general e-lifts and the actual crossing.
* p∤w in the c≤3 equivalence follows.

Nothing further is needed.

## 2. §10 — checked line by line

* **Maps.** For 2≤a<p and 1≤x≤p, the quotient (p+x)/a lies in [(p+1)/(p−1), p], so T_a maps {1,…,p} into itself. T_a is
  nondecreasing, and it jumps by at most 1, since a≥2.
* **Traces.** tr(K(w)K(w′)) = Σ_{a,b} w_a w′_b N_ab, where N_ab counts the pairs with x=T_a(y), y=T_b(x). Since every
  N_ab≥1, the baselines (p−2)² and (p−2)Σχ are the N_ab≡1 values.
* **The floors solve.**
  * The real solution is X=(b+1)p/(ab−1), Y=(a+1)p/(ab−1).
  * a⌊X⌋ is an integer ≤ aX = p+Y, so a⌊X⌋ ≤ p+⌊Y⌋. Also (p+⌊Y⌋)/a ≤ X. Together these give T_a(⌊Y⌋)=⌊X⌋, and the
    same argument for b gives T_b(⌊X⌋)=⌊Y⌋.
  * X≤p ⇔ b(a−1)≥2, with equality only at (2,2).
  * X>1 because ab−1 < p(b+1).
* **Rigidity.**
  * For two fixed pairs, monotonicity forces i,j>0 together.
  * ax≤p+y<a(x+1) gives j ≥ a(i−1)+1, and symmetrically i ≥ b(j−1)+1. With a,b≥2 these force i=j=1.
  * Then p+y < ax′ ≤ p+y+1, so ax′=p+y′. The larger pair is therefore exact.
  * Hence N_ab∈{1,2}, and N_ab=2 ⇔ X is an integer. The converse (X−1,Y−1) works because ⌊X−1/a⌋=X−1.
* **Words.** Suppose (a,b)≠(2,2). Then 1<X<p, so p|ab−1. Put t=(ab−1)/p; then a=tY−1, b=tX−1 and p=tXY−X−Y.
  * In FABLE's notation (u,v)=(X,Y), so A=tX−1=b and A\*=tY−1=a. vA=p+u gives b≡X/Y, so χ(a)=χ(b)=χ(XY).
  * A negative label is therefore exactly a word with (uv/p)=−1. By FABLE Thm 1 (coordinate form, gcd(XY,p)=1 here) such
    a word has a five-slot ES identity. ✓
* **(2,2).** It is not a word (3∤p), and it contributes 1−χ(2), which is 0 at p≡1 mod 8. Every hard class mod 840 is
  ≡1 mod 8. ✓
* **The two-sided twist.** On every extra pair χ(a)χ(b)=χ(ab)=1, including (2,2). Hence tr(K(χ)²)−(Σχ)² equals the
  unsigned excess. ✓
* **Differences.** Δ(Kf)(x) = Σ_a w_a [a | p+x] Δf((p+x)/a), so M has w_a at row i=aj−p, column j. tr(M_aM_b) counts the
  pairs i=aj−p, j=bi−p in [2,p]², i.e. exactly the exact pairs, (2,2) included. So tr K² = (Σw)² + tr M², and the
  difference basis just restates the excess. ✓

**Numerical replay** (`r2.py`, below; 4 s; all primes p≡1 mod 4, 5≤p<230; brute force over every (a,b) and every x). All
of the following checks give **0 violations**:
* the floor pair is always fixed;
* N_ab∈{1,2}, with N_ab=2 ⇔ (b+1)p≡0 mod (ab−1);
* the two pairs differ by (1,1), and the larger is (X,Y);
* tr(M_aM_b) summed equals the unsigned excess, and the χχ-twisted excess equals it too;
* every non-(2,2) extra pair is a word with χ(a)=χ(XY);
* at p≡1 mod 8 the strict inequality ⇔ a negative word among the extra pairs;
* at p≡5 mod 8 the inequality is always strict, through (2,2) alone.

For p<120 I compared against all words with X,Y≥2 (any t≥1). The only words not produced are (t,X,Y)=(1,2,p+2) and
(1,p+2,2), whose labels 1 and p+1 lie outside [2,p).

## 3. Suggested narrowings (wording only; no change to verdicts)

* **N1 (hypothesis at the display).** The first sentence calls this "the test for ordinary ES", but sufficiency holds only
  when χ(2)=1. At p≡5 mod 8 the inequality is strict through the (2,2) pair alone, which is not a word, so it would prove
  nothing. Such p are ES-trivial anyway, and the note does say "for hard p" two paragraphs later. Better: state p≡1 mod 8
  (or "hard p") in the displayed test itself.
* **N2 (boundary words).** Not quite every word occurs: the t=1 words (1,2,p+2) and (1,p+2,2) are missed. Their sign is
  (2(p+2)/p)=(4/p)=+1, so they never matter for the test. Suggest "every word with labels in [2,p)", or note this
  exception. It depends on whether "interior word" already excludes t=1; it does if all letters must be ≥2.
* **N3 (what the test is).** At p≡1 mod 8 the strict inequality is *equivalent* to the existence of a negative word
  p=tXY−X−Y with X,Y≥2 (up to N2). By FABLE Thm 1 that is a sub-statement of ES₅ on length-three words. So "would
  suffice, not be necessary" is right for ES as a whole, but the trace form adds no information beyond that word count.
  The note's final paragraph says this in effect ("monotone contraction gives the baseline"). A single "equivalently" would
  make it explicit and prevent anyone from mistaking the trace form for a weaker or new criterion.

## 4. §0 and section labels (whole note)

* **Label line** "PROVED (rel. EGZ for §§2,5; §7 classification elementary); finite §§4–5,7–9 checks CERTIFIED": accurate
  against R0/R1a/R1b/R1c. Optionally add "§§6, 9–10 elementary lemmas PROVED". These are the forced q-letter, the crossing
  identity with the δ≤3 ⇔ c≤3 equivalence, and the floor-pair lemma. They are currently labelled only in the body.
* **Result line.** It still mentions only §§5–7. That is acceptable, since §§8–10 are a method counterexample (29761),
  a reduction to a known parameter restriction, and a failed attempt. Optionally add "(§8 shows retaining one p²−4 base
  fails at 29761)".
* **Review line.** It should add this report for §10 at 5aa7ea335.
* **Section headers.** §10 is correctly marked "(failed attempt)". §§1–9 carry labels consistent with my earlier reports.
* **Triage.** NULL with STATUS delta none: agree for the whole note. The only master-file candidates are a WAVES line and
  an optional FRONTIER §6 METHOD-CX line for the §8 kill (R1c).

## 5. Not checked

* LOWERTAIL_ROUND2_FABLE Thm 1 was taken as reviewed. I re-derived only the label dictionary.
* The B4 and principal-cycle Assessment sentences.
* Lean; external literature.

<details><summary>r2.py</summary>

```python
"""Opus R2 checks of INTERIOR §10 (floor maps T_a(x)=floor((p+x)/a), 2<=a<p, on {1..p})."""
from math import isqrt
def isprime(n): return n > 1 and all(n % d for d in range(2, isqrt(n)+1))
def chi(a, p): return 1 if pow(a, (p-1)//2, p) == 1 else -1
viol = 0; rows = []
for p in range(5, 230, 4):
    if not isprime(p): continue
    P = range(1, p+1); A = range(2, p)
    T = {a: [0] + [(p+x)//a for x in P] for a in A}
    assert all(1 <= T[a][x] <= p for a in A for x in P)
    exc_u = exc_s = exc_ss = 0; extra = []; trM2u = trM2s = 0
    for a in A:
        for b in A:
            fix = [(x, T[b][x]) for x in P if T[a][T[b][x]] == x]       # x=T_a(y), y=T_b(x)
            N = len(fix)
            X, Y = (b+1)*p//(a*b-1), (a+1)*p//(a*b-1)                     # floors of real solution
            if (X, Y) not in fix: viol += 1
            exact = (b+1)*p % (a*b-1) == 0
            if N not in (1, 2) or (N == 2) != exact: viol += 1
            if N == 2:
                (x1, y1), (x2, y2) = sorted(fix)
                if (x2-x1, y2-y1) != (1, 1) or (x2, y2) != (X, Y): viol += 1
                extra.append((a, b, X, Y))
            exc_u += N-1; exc_s += chi(a, p)*(N-1); exc_ss += chi(a, p)*chi(b, p)*(N-1)
            # difference matrix M_{i,j}=1 iff i = a j - p (rows/cols 2..p); trace of M_a M_b
            trM2u += sum(1 for j in range(2, p+1) if 2 <= a*j-p <= p and b*(a*j-p)-p == j)
    if trM2u != exc_u or exc_ss != exc_u: viol += 1
    # words: p = t X Y - X - Y with X,Y>=2, t>=1
    words = [(t, X, Y) for t in range(1, p+3) for X in range(2, p+3) for Y in range(2, p+3) if t*X*Y - X - Y == p] if p < 120 else None
    interior = [(a, b, X, Y) for a, b, X, Y in extra if (a, b) != (2, 2)]
    for a, b, X, Y in interior:
        t = (a*b-1)//p
        if (a*b-1) % p or t*X*Y - X - Y != p or a != t*Y-1 or b != t*X-1 or chi(a, p) != chi(X*Y % p, p): viol += 1
    if words is not None:
        got = {((a*b-1)//p, X, Y) for a, b, X, Y in interior}
        missing = set(words) - got
        if any(chi(X*Y % p, p) == -1 for t, X, Y in missing): viol += 1
        rows.append((p, p % 8, len(words), len(got), sorted(missing)))
    negwords = sum(1 for a, b, X, Y in interior if chi(a, p) == -1)
    strict = (exc_u - exc_s) > 0
    if p % 8 == 1 and strict != (negwords > 0): viol += 1
    if p % 8 == 5 and not strict: viol += 1   # (2,2) pair alone makes it strict at p==5 mod 8
print('violations:', viol)
for r in rows[:6]: print(' p, p mod 8, #words(X,Y>=2), #from fixed pairs, missing:', r)
```
</details>
