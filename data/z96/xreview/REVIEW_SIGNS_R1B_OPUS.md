# Cross-lab hostile review (Opus) — z96 SIGNS R1b supplement (§§6–8)

**Range reviewed:** `1917d4412..4b1af484c`. This is the single commit `4b1af484c`. It changes:
* `notes/z96/SIGNS.md`: edits to §0, §2, §3 and §5, plus new §§6–8;
* `scripts/z96_signs.py`: one assertion added;
* `scripts/z96_signs_ratio.py`: new.

**Author lab:** Astra (GPT). **Reviewer:** Claude Opus.
**Previous round:** `data/z96/xreview/REVIEW_SIGNS_OPUS.md` (R1a, through `1917d4412`).
**Dependencies:**
* `SIGNED_REFACTOR.md` §2: valuation lemma and colour (2a).
* `notes/z93/DIRECT.md` §2 criterion (2): identified as the k=1 subcase.
* FRONTIER §2.1, line 1054: the (★) zero list.

## Verdict

| Item | Verdict |
|---|---|
| Edits to earlier sections: §2 sentence that p∤U,V; §3 relabelled CERTIFIED; F4 row; §0 Review line; script divisibility assertion | **Accurate.** They implement R1a's optional suggestions. Citing my R1a replay as the second engine for §3 is correct. 409, 577, 5569 and 9601 are (★) zeros per FRONTIER l.1054. |
| §6 angular variable | **Correct** (PROVED, elementary). |
| §7 I→I exchange, its converse, II→II exclusion, the one-sided I→II "second output" and its exact converse | **Correct** (PROVED). Exhaustively confirmed at 10 primes (below). |
| §8 I→II criterion `L \| kt, L≡−1 mod 4ab`, and II→I impossibility by Vieta descent | **Correct** (PROVED). The descent is airtight. |
| §7 EVIDENCE: hits at 174169, 422041, 317209 and 16267729; the 54 and 98 ordered-option counts; one-sided misses at 317209 (m=1) and 16267729 (both); the exchange examples | **Independently replayed, exact match.** These can be upgraded to CERTIFIED (two engines). |

**No errors found. Required fixes: none.**
* Triage NULL and STATUS delta "none" are still appropriate.
* §0's Result sentence is correctly scoped, with no existence claim.
* Nothing here is an ES proof or disproof.
* A FRONTIER §6 line, merged with the R1a one, would be suitable, e.g.: "signed→positive transfers: conorm similarity is Type II only (m≥q); ratio transfer is Type I only (II donors excluded by valuation/descent); one-sided exchanges = z93 (2) generalised, both fail at 16267729 while a two-sided exchange and an I→II divisor-mix succeed".

## Hand verification

**§6 conorms.** Columns h and h−w give conorms (F[h]−⟨h,w⟩, ⟨h,w⟩, s−⟨h,w⟩). The Gram identity F[h]s−⟨h,w⟩² = D_S·det(w,h)² turns these into s(D_S y²−x(1−x), x, 1−x).
* The p-carriers of a Type II output are coprime b′,d′ (§2), so x=b/(b+d) in lowest terms identifies b′=b and d′=d.
* The first conorm is (pe₀η²−bd)/(b+d), since D_S y²(b+d)² = pe₀η².
* Equating it with bd/(pf) and using 4ebdf=pf+b+d gives e=e₀(pη/(2bd))².
* The converse holds at rational level. Clearing denominators of both columns keeps the primitive conorms. The WLOG choice of which conorm is p-free is a unimodular change.

**§7 donor form.** S=u(ab,−bt,−pat) with kt=pa+b is exactly §2 Type I with u=e, a=b₂, b=d₂, t=h₂.
* u is the gcd: (a,t)=1 and (b,t)=1 follow from kt=pa+b and p∤b.
* Output identity: j=kn/m and e=u+(k/m)r give 4abe−p=j and jh=kt.
* The output shape e(ab,bh,pah) is forced whichever p-free slot of a positive Type I triple carries the ratio.
* Reverse direction: (k,4ab)=(p,4ab)=1 lets g=(j,k) be divided out of j+k≡0 mod 4ab.

**§7 II→II exclusion.** A Type II donor and output with the same p-slot ratio a:b need j,k ≤ a+b with j+k ≡ 0 mod 4ab. That is impossible when ab>1, since a+b<2ab. When a=b=1 it is impossible because j=4e−p≡3 mod 4 and j|2.

**§7 second output.** r(bd,pab,pad) solves 4rabd=pa+b+d, and Ld=pa+b with L=4abr−1.
* Both converse branches are exact. With m=1 we need n=L|t, i.e. k|d, and k≤d<p. With n=1 we need m=L|k=jL, i.e. j|d, with jL<p and jL≡p mod 4ab.
* The k=1 case is z93 (2), with z93's k equal to this L.

**§8 I→II.** For a Type I donor the ratio b:pa has v_p=−1. By the valuation lemma, a Type II output must then be r(pab,bd,pad) with b′=b and f=a; here gcd(b′,f)=1 is from §2. So the criterion is exactly L | pa+b = kt with L≡−1 mod 4ab. The 16267729 example checks out: L=21·259, with 21 | k and 259 | t.

**§8 II→I.** A Type II donor's ratio a:b is p-free, so it must land on the two p-free slots of a Type I output. That gives e(pab,ah,bh) with p∤h, hence pj=4eab−1, jh=a+b and jk≡−1 mod 4ab. Then (a+b)²=(jk)(ht) gives (a+b)²+M=4RMab.
* RM=1 is impossible: it reduces to (a−b)²+1=0.
* For RM≥2, Vieta gives a second root a′=(b²+M)/a>0. The quadratic at b equals M−4(RM−1)b²<0, because 4(RM−1)>M ⇔ M(4R−1)>4, which holds when RM≥2. So a′<b<a, contradicting minimality.
* Brute search over R<30, M<200, a,b<200 finds no solutions, consistent with this.

## Independent replays

Code is in `/tmp/xsigns/r1b.py`, not committed per the brief. Each run used `ulimit -v 3000000`, `timeout 90` and took under 3 s.

1. **Exhaustive brute force of ratio transfers** at p = 13, 73, 193, 409, 577, 1009, 2521, 3361, 5569, 9601. Signed solutions came from my own R1a enumerator (smallest-|denominator| rule). For every two-negative S, I collected every positive P with any ordered slot pair i≠j satisfying P_i/P_j = (ratio of S's negatives).
   * **No Type II donor has any ratio output.** This covers §7 II→II and §8 II→I; 2–101 Type II donors per prime.
   * For each Type I donor, the brute-force Type I output set **equals** the §7 prediction (coprime m|k, n|t, 4ab|m+n).
   * The brute-force Type II output set **equals** the §8 prediction (L|pa+b, L≡−1 mod 4ab).
   * The set of one-sided exchanges, read off from the brute-force (m,n), **equals** both my enumeration (item 2) and the author's `comparable()`.
2. **Independent positive Type II enumerator.** It loops over X∈(p/4,(p+1)/3] and solves 1/Y′+1/Z′=(4X−p)/X; this differs from the author's (r,i,l) loop.
   * It equals the full enumeration's Type II count at the 10 primes above.
   * At 174169, 422041, 317209 and 16267729 it gives **36/35/27/49 unordered = 72/70/54/98 ordered** options.
   * The one-sided hit sets equal the author's output exactly. In particular there is no m=1 hit at 317209 and only the j=11 n=1 hit; there is **no hit at all at 16267729**; and (1,9,13,2,3105,17) is a hit at 422041.
   * Every hit was re-verified by building the donor and output(s) and checking them with `Fraction`.
3. **Exchange examples.** These were verified with exact Fractions and ratio checks:
   * 317209 gives (m,n)=(10299,1) and (33,7).
   * 16267729 gives (13,59).
   * The I→II example at 16267729 has r=80, d=50846.
   * At p=13 the only positive Type II is (4,26,52), with e=2.
4. The author's `z96_signs_ratio.py` reruns in 1.1 s with the stated limits.

## Optional (non-blocking)

* §0 and §7: the one-sided misses at 317209 and 16267729, and the exchange examples, now have a second engine. They can be relabelled CERTIFIED, citing this review.
* §8: state explicitly that this II→I exclusion and §7's II→II exclusion together cover every ratio-preserving placement. The valuation pins the pair to the p-slots or the p-free slots respectively. The text implies this, and my brute force confirms it.
* §8: the descent is standard Vieta jumping. A one-word attribution is courteous; no novelty is claimed.
* §6: "even on the empty donor at 13 (§4)" is cryptic. Say "at 13, where the j-family supplies no matching donor".

## Not checked

* The "Assessment" sentences in §6 ("no extra rounding parameter") and in the §7/§8 gap paragraphs. They are interpretive, not theorems.
* Literature priority for §§7–8.
* The brute-force converse checks only reach p ≤ 9601. At the large primes the misses rely on the converse proofs, which I verified by hand, plus the matching enumerations.
