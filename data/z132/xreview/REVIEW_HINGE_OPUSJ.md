# REVIEW_HINGE_OPUSJ — hostile delta audit of HINGE §5 "One small instance" (f36584cd8)

Reviewer: Opus 5.5 (Claude). The author is Astra, so this is a cross-lab review. Scope: **only** the 6-line paragraph added in
f36584cd8 (`notes/z132/HINGE.md` §5, p=1645561). The diff 2931fa5f4..f36584cd8 also touches EIGHTH.md and FIVE.md, but HINGE.md
changes only in this paragraph. No other section of HINGE was reviewed, and neither was the asymptotic theorem of §5.

**Verdict: ACCEPT.** Two optional nits are listed below. Triage: DATA/NULL (an illustration). STATUS delta: none.

## Replay (exact integer and Fraction arithmetic; uv; ulimit -v 1 GB; timeout 90 s; one process; mktemp -d scratch; under 10 s)
Everything below was recomputed independently. Every item matches the note.
* p = 8rtq − v with v = r+2q = 39 gives p = 1645561. It is prime by trial division through isqrt = 1282. p ≡ 1 mod 840.
  The other conditions hold: r=5 is odd, squarefree and ≡ 1 mod 4; c=11 and q=17 are prime; 2c | t with t/(2c) = 110 = W;
  λ = 67 ≡ 3 mod 8; (W,(λ+1)/4) = (110,17) = 1; (−p/λ) = 1; (r, λ(λ+1)/4) = 1.
* Conditions (12)–(13) hold: q ≡ −(p+r)/2 mod 8rc; 2q | p+r; c ∤ p+r; 16rcq | p+r+2q; c ∤ r+2q.
* The levels are k₀ = (p+4W²)/λ = 25283, k = v+4r²t = 242039 and k′ = v = 39. Each is ≡ 3 mod 4, below p and coprime to p.
  The x values are 417711, 471900 (= rtv) and 411400 (= 2rtq); gcd(x₀, W) = 1.
* **The minima and their uniqueness.** I enumerated F | x, a | x/F and 1 ≤ z ≤ Z with (z, x/(Fa)) = 1, testing
  k | T + 4Fa²z² for both T = 1 and T = p.
  * k₀ (Z = 110): 2526 triples (F,a,z), so 5052 tests. Only one hits: (T,F,a,z) = (p,1,1,110).
  * k (Z = 10): 2·11502 = 23004 tests. Only one hits: (p,5,2420,10).

  The minima are therefore 110 at k₀ and 10 at k. Each is unique, and no Type I hit occurs at either level.
* **The test is the right one.** I verified that k | T + 4Fa²z² is equivalent to ISLAND's k | V + p^δ a z² on every enumerated
  tuple (assertion). This follows from gcd(4Fa, k) | gcd(x, k) = gcd(p, k) = 1. The coprimality filter is exactly the
  normalisation a = (u, x/F).
* **The triples.** I used the triple x, pFas, pFVs/z² with s = (V+az²)/k. Each sums exactly to 4/p.
  * k₀: credit 1, debt 110, s = 17. The triple is 417711, 17p, 11685271824807/12100.
  * k: credit 12100 = rt, debt 10 = 2r, s = 1. The triple is 471900, **19911288100**, 64176879/20 (= pv/(4r), nonintegral).
  * k′: credit 12100, debt 1. The triple is **411400, 19911288100, 135396759080**. It is integral and equals 2rtq, prt, 2pqt.
* **The claims about the chain.** Each credit contains the previous debt (110 | 12100 and 10 | 12100), and 1 | rt | rt holds.
  The middle second denominator prt is retained. The first arrow changes all three denominators (417711 → 471900,
  17p → 12100p, and the third).

## Critique
* The label and scope are correct. The instance is called EVIDENCE and "not in the asymptotic ranges", and the minima are
  claimed "only at these levels". The locks of §2 and CHARGE are asymptotic; at this p they are replaced by direct
  enumeration, which is legitimate. Nothing in the paragraph is over-claimed.
* Optional nit 1 (HINGE §5, instance): "5052 and 23004 tests" counts (T,F,a,z) tuples, that is, 2 × 2526 and 2 × 11502
  triples. Saying so would avoid off-by-2× confusion on replay. "credit" and "debt" here mean F·a and z (with u = az); one
  clause would make the paragraph self-contained.
* Optional nit 2: the commit message says "replayable", but no script or data file was committed. The prose recipe is
  sufficient (I replayed it from the prose alone). A ~40-line `scripts/` replay would match the AGENTS convention.

## Not checked
* The §5 theorem: the almost-all supply, BV, the moments, uniformity in λ and its use of CHARGE §3.
* §§0–4 and §6, and the EIGHTH.md and FIVE.md diffs.
* Whether this p has other, unrelated ES solutions. That is irrelevant to the claim.
